# Changelog

## [1.2.6] - 2026-12-28

### Build system & dependencies

- **build:** avoid dangling Glib list handles from `std::vector` returns
- **build:** runtime detection for mkisofs/genisoimage/xoriso ISO creation
- **build:** fix ffmpeg -format pattern detection for modern ffmpeg
- **build:** port from `libxml++-2.6` to `libxml++-3.0`

## [1.2.5] - 2026-12-27

### Build system & dependencies

- **build:** fix scons4 and python3 compatibility
- **build:** fix boost system library detection
- **build:** fix boost 1.91 compatibility
- **build:** fix ffmpeg5 compatibility
- **build:** fix ffmpeg8 compatibility
- **build:** fix gcc signal handler
- Add `#include` directives to support boost 1.78
- Replace deprecated `std::auto_ptr`
- Replace deprecated boost APIs
- Remove deprecated `throw` specifications

### GCC / C++ compatibility

- Fix pointer cannot be casted to boolean implicitly
- Fix C++11 literal warnings
- Resolve operator ambiguity (required for g++ 7.1)
- Make compatible with ffmpeg 3.0
- Fix ffmpeg codecid

### Documentation & translations

- **docs:** modernize README to Markdown format
- Update README
- Spanish for desktop config file
- `po/de.po:` fix placeholder translations
- Clean up German translation file
