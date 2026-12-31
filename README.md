# Generators for OpenBLAS Meson builds

Parser helpers and retained build examples for keeping OpenBLAS `meson.build` files synchronized with upstream `Makefile` and `CMake` definitions.

Published documentation lives at [haozeke.github.io/openblas_buildsys_snips](https://haozeke.github.io/openblas_buildsys_snips/). See `readme.md` and `readme_src.org` for extended usage notes.

## Usage

```bash
pdm install -dG testing
pdm run test
pdm install -dG docs
emacs --script scripts/clean_and_convert.el
pdm run mkdoc
```

## License

Released under the terms in `LICENSE`.
