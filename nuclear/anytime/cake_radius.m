// stdin: uint32 width,height, then two float32 planes: residuals and anchor mask.
// stdout: one residual plane per checkpoint; stderr: JSON device/timing receipt.
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <stdio.h>

static NSString *const source =
@"#include <metal_stdlib>\n"
 "using namespace metal;\n"
 "kernel void relax(device const float *a [[buffer(0)]], device float *b [[buffer(1)]],"
 "device const float *anchor [[buffer(2)]], device const float *mask [[buffer(3)]],"
 "constant uint2 &size [[buffer(4)]], uint2 p [[thread_position_in_grid]]) {"
 "uint w=size.x, h=size.y, i=p.y*w+p.x;"
 "uint l=i-(p.x>0), r=i+(p.x+1<w), u=i-w*(p.y>0), d=i+w*(p.y+1<h);"
 "b[i]=mask[i]>0 ? anchor[i] : 0.10f*a[i]+0.35f*(a[l]+a[r])+0.10f*(a[u]+a[d]);"
 "}";

int main(void) { @autoreleasepool {
    id<MTLDevice> gpu = MTLCreateSystemDefaultDevice();
    if (!gpu) { fprintf(stderr,"Metal device required\n"); return 1; }
    NSError *error = nil;
    id<MTLLibrary> lib = [gpu newLibraryWithSource:source options:nil error:&error];
    if (!lib) { NSLog(@"%@",error); return 1; }
    id<MTLComputePipelineState> pipe =
        [gpu newComputePipelineStateWithFunction:[lib newFunctionWithName:@"relax"] error:&error];
    if (!pipe) { NSLog(@"%@",error); return 1; }
    uint32_t size[2];
    if (fread(size,sizeof(size),1,stdin)!=1 || !size[0] || !size[1] ||
        (uint64_t)size[0]*size[1] > 1000000) return 2;
    NSUInteger bytes=(NSUInteger)size[0]*size[1]*sizeof(float);
    id<MTLBuffer> buffers[4];
    for (int i=0;i<4;i++) {
        buffers[i]=[gpu newBufferWithLength:bytes options:MTLResourceStorageModeShared];
        if (!buffers[i]) return 1;
        if (i>=2 && fread(buffers[i].contents,bytes,1,stdin)!=1) return 2;
    }
    memcpy(buffers[0].contents,buffers[2].contents,bytes);
    id<MTLCommandQueue> queue=[gpu newCommandQueue];
    NSMutableArray *times=[NSMutableArray array];
    int completed=0, checkpoints[]={1,4,16,64};
    for (int k=0;k<4;k++) {
        id<MTLCommandBuffer> cmd=[queue commandBuffer];
        double start=NSProcessInfo.processInfo.systemUptime;
        for (;completed<checkpoints[k];completed++) {
            id<MTLComputeCommandEncoder> enc=[cmd computeCommandEncoder];
            [enc setComputePipelineState:pipe];
            [enc setBuffer:buffers[completed%2] offset:0 atIndex:0];
            [enc setBuffer:buffers[1-completed%2] offset:0 atIndex:1];
            [enc setBuffer:buffers[2] offset:0 atIndex:2];
            [enc setBuffer:buffers[3] offset:0 atIndex:3];
            [enc setBytes:size length:sizeof(size) atIndex:4];
            [enc dispatchThreads:MTLSizeMake(size[0],size[1],1)
             threadsPerThreadgroup:MTLSizeMake(8,8,1)];
            [enc endEncoding];
        }
        [cmd commit]; [cmd waitUntilCompleted];
        double wall=NSProcessInfo.processInfo.systemUptime-start;
        if (cmd.status!=MTLCommandBufferStatusCompleted || cmd.GPUEndTime<=cmd.GPUStartTime) {
            NSLog(@"missing GPU completion/timestamps: %@",cmd.error); return 1;
        }
        [times addObject:@{@"pass":@(completed),@"wall_ms":@(1000*wall),
            @"gpu_ms":@(1000*(cmd.GPUEndTime-cmd.GPUStartTime))}];
        if (fwrite(buffers[completed%2].contents,bytes,1,stdout)!=1) return 2;
    }
    NSDictionary *receipt=@{@"device":gpu.name,@"registry_id":@(gpu.registryID),
        @"host":NSProcessInfo.processInfo.hostName,@"batches":times};
    NSData *json=[NSJSONSerialization dataWithJSONObject:receipt options:0 error:&error];
    fwrite(json.bytes,json.length,1,stderr);
    return 0;
} }
