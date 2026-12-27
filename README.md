# About Bombono DVD

Bombono DVD is DVD authoring program with nice and clean GUI.
The project homepage is

http://bombono.com

Bombono DVD is 'Open Source' and licensed under GPL 
(GNU General Public License, version 2), see COPYING. Boost Library is under 
Boost Software License Version 1.0, see boost-lib/LICENSE_1_0.txt. The 
following code is licensed under LGPL (GNU Library General Public License, 
version 2 or later), see docs/COPYING.LIB:

- src/mgui/sdk/libgnome
- code from GTK+, in src/mgui/author/output.cpp
- libs/mpeg2dec/src/getopt.c

Boyer-Moore algorithm code in src/mlib/sdk/memmem.h is licensed under docs/Python-License.txt.

## Author

- Ilya Murav'jov <muravev@yandex.ru>

## Contributors

- Tekkno Genius <tekknogenius@gmail.com>
- wronguser <wronguser@users.sourceforge.net>
- abstrusus@users.sourceforge.net
- dietrichmartin@users.sourceforge.net
- Thomas Bartosik <tbartdev@gmx-topmail.de>

## Design

- Ilya Murav'jov
- Aleksandr Finogentov

## Installation Instructions

### I. Requirements

- gtk+           >= 2.8,- http://www.gtk.org/
- gtkmm          >= 2.4,- http://www.gtkmm.org/
- SCons          >= 4.0,- http://www.scons.org/
- Python         >= 3,- https://www.python.org/
- mjpegtools     >= 1.8.0,- http://mjpeg.sourceforge.net/
- libdvdread     - http://www.dtek.chalmers.se/groups/dvd/
- dvdauthor      - http://dvdauthor.sourceforge.net/
- dvd+rw-tools   - http://fy.chalmers.se/~appro/linux/DVD+RW/
- twolame        - http://www.twolame.org/
- libxml++       >= 3.0,- http://libxmlplusplus.sourceforge.net/
- ffmpeg:        - http://www.ffmpeg.org/
  - libavformat, libswscale (compatible with ffmpeg 5 and ffmpeg 8)
  - (runtime) ffmpeg converter
- enca:          - http://gitorious.org/enca

### II. You need SCons and Python 3 to build Bombono DVD

You need SCons (>= 4.0) and Python 3 to build Bombono DVD - maybe the best build tool ever. ;)
SCons is just make&autotools&libtool all together. Type:

1) unpack

   ```bash
   $ tar -xjf bombono-dvd-0.5.tar.bz2 
   $ cd bombono-dvd-0.5
   ```

2) build

   ```bash
   $ scons
   ```

3) install (to /usr/local)

   ```bash
   $ sudo scons install
   ```

   or to anywhere

   ```bash
   $ sudo scons PREFIX=<anywhere> install
   ```

You can see other options to build:

```bash
$ scons -h
```

For instance:

```bash
$ scons BUILD_CFG=debug     # for debugging
$ scons TEST=1              # run tests
```

### III. Packaging Bombono DVD

- for those who is accustomed to 'configure; make; make install' sequence:

  ```bash
  $ scons PREFIX=/usr DESTDIR=$(CURDIR)/debian/bombono-dvd
  ...
  # fixing build errors
  $ scons
  ...
  $ scons install
  ```

- see ./debian for Debian-based distros
- see ./tools/scripts/bombono-dvd.spec for RPM-based distros

## Documentation

See http://bombono.com/Documentation
