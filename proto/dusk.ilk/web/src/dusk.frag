#version 300 es
precision highp float;
uniform highp sampler2D photo;
out vec4 px;
void main() {
  px = texelFetch(photo, ivec2(gl_FragCoord.xy), 0);
  px *= vec4(1.6, 1.6, 1.6, 1.0);
  px *= vec4(0.8, 0.49, 0.45, 1.0);
}
