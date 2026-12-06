{
  description = "ILK: the interlinear kernel package tool (ilk) and its worked example, proto/mayaz.ilk";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "aarch64-linux" "x86_64-linux" "aarch64-darwin" "x86_64-darwin" ];
      forAll = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});

      # The checker's Python: NumPy and SciPy for the laws, onnx for the package's executable spec
      # (proto/ref/spec.py), tokenizers and PyYAML for the Mayaz text renderer the driver evidence goes through.
      pythonFor = pkgs: pkgs.python3.withPackages (ps: with ps; [ numpy scipy onnx tokenizers pyyaml ]);

      # Native tools ilk calls by name. Linux: gcc and as build the CPU tiers, objdump runs `cap`, glslc compiles
      # the Vulkan tier (the Vulkan loader and GPU driver stay the host's: ilk finds them in /usr/lib and
      # /etc/vulkan). They go at the END of PATH: a host toolchain wins when there is one, so published binaries
      # link against the host's libc rather than a Nix store path; on a bare machine these build and check.
      # macOS: the CPU tiers, Metal and Core ML need Apple's toolchain and SDK (Xcode command line tools,
      # /usr/bin/gcc = clang), which Nix does not replace; Core ML also needs a Python with coremltools
      # ($ILK_COREML_PYTHON or PKG/../.venv-coreml).
      nativeFor = pkgs: pkgs.lib.optionals pkgs.stdenv.hostPlatform.isLinux (with pkgs; [ gcc binutils shaderc ]);

      ilkFor = pkgs:
        let python = pythonFor pkgs;
        in pkgs.stdenvNoCC.mkDerivation {
          pname = "ilk";
          version = "0.2";
          src = ./ilk;              # the tool only: ilk.py, its helpers and its vendored headers
          nativeBuildInputs = [ pkgs.makeWrapper ];
          dontBuild = true;
          installPhase = ''
            runHook preInstall
            mkdir -p $out/libexec/ilk $out/bin
            cp -r . $out/libexec/ilk/
            # Package paths are explicit arguments; ilk writes only beside the package (PKG/../build,
            # PKG/../ledger.json, PKG/bin), never into the store.
            makeWrapper ${python}/bin/python3 $out/bin/ilk \
              --add-flags $out/libexec/ilk/ilk.py \
              --set PYTHONDONTWRITEBYTECODE 1 \
              --suffix PATH : ${pkgs.lib.makeBinPath (nativeFor pkgs)}
            runHook postInstall
          '';
          passthru = { inherit python; };
          meta = {
            description = "Align, check, build and merge interlinear kernel packages (ILK 0.2)";
            mainProgram = "ilk";
            platforms = systems;
          };
        };
    in {
      packages = forAll (pkgs: rec {
        ilk = ilkFor pkgs;
        default = ilk;
      });

      apps = forAll (pkgs: rec {
        ilk = { type = "app"; program = "${self.packages.${pkgs.stdenv.hostPlatform.system}.ilk}/bin/ilk"; };
        default = ilk;
      });

      # `nix develop`: the same Python and native tools, for the tests and the scripts under ilk/ and proto/.
      devShells = forAll (pkgs: {
        default = pkgs.mkShellNoCC { packages = [ (pythonFor pkgs) ] ++ nativeFor pkgs; };
      });
    };
}
