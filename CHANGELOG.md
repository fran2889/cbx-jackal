# Changelog

## 0.1.0 (2026-12-30)


### Features

* add --format, so the naming rule has a format to read ([b4fbde2](https://github.com/fran2889/cbx-jackal/commit/b4fbde2c8df166e549b13bc5fcb43d0b259aa9c1))
* add cbx-jackal: lossless, reversible CBZ to JXL transcoder ([da961cf](https://github.com/fran2889/cbx-jackal/commit/da961cfa1b5e273fed7dc93d5483c5e017bff54a))
* add CLI surface with --max-width and --max-height flags ([4841f31](https://github.com/fran2889/cbx-jackal/commit/4841f31737f5ef7018228f91a6bf3fea72bbce43))
* add geometry.py with EXIF orientation handling and spread detection ([8e30211](https://github.com/fran2889/cbx-jackal/commit/8e30211baaa53798c99dadda276b1b07c0f326c8))
* add per-page reporting for downscaled and spread-exempt pages ([12490bc](https://github.com/fran2889/cbx-jackal/commit/12490bc7996daa95f57aa6fb3d21b2f0e7b94d10))
* add RAR support for reading comic archives ([6e565b7](https://github.com/fran2889/cbx-jackal/commit/6e565b75d6354eef119a6e46b91024fb32484c1d))
* add resize.py with magick invocation for downscaling ([ef38db3](https://github.com/fran2889/cbx-jackal/commit/ef38db3b5eae44e39d09e82f559bb91711944876))
* build the source seam, with a stub that proves it ([02b1aa9](https://github.com/fran2889/cbx-jackal/commit/02b1aa9a91ab1bf4bb979257e112d9843fde4351))
* complete Entry 1 (spike), Entry 2 (fixtures), and Entry 7 (spec updates) for bounded-downscaling epic ([5ae9047](https://github.com/fran2889/cbx-jackal/commit/5ae9047c09a083f314e6a31c66b46f3d701e8e40))
* convert a directory or a pattern, not just explicit paths ([24844b8](https://github.com/fran2889/cbx-jackal/commit/24844b8af12eacb4101c0ed829e2d8b8a43f0868))
* **downscaling:** complete bounded downscaling integration (Entries 12-15) ([e48decb](https://github.com/fran2889/cbx-jackal/commit/e48decb4b3529a35c3dd7ffd3e5f703f6dcc1eb3))
* finish epic-bounded-downscaling (R1) ([a8eb060](https://github.com/fran2889/cbx-jackal/commit/a8eb0608cb5c4f46da1f80ceb25941965a47ea35))
* read CB7 and 7Z behind the source seam ([927c658](https://github.com/fran2889/cbx-jackal/commit/927c658df4ede6ca39a0ed22a636bdc50468504e))
* stage the preflight through a tool registry ([4bc0655](https://github.com/fran2889/cbx-jackal/commit/4bc0655f12359f7837c47903d99935450367b925))
* use unrar instead of 7z for RAR/CBR/CBT files with no fallback ([01a77bf](https://github.com/fran2889/cbx-jackal/commit/01a77bf6fcb4048ad3963cd0b48823f88941ca7a))


### Bug Fixes

* narrow two optional values the checker cannot follow ([9eb5656](https://github.com/fran2889/cbx-jackal/commit/9eb56564eb7712a66e5b8ddf13fb59c792bc4ef3))
* pin Catrom resampling filter for downscaled pages ([0f42ec3](https://github.com/fran2889/cbx-jackal/commit/0f42ec37e6cb82a28fe1eabce58a3d99292bbe05))
* refuse a .jpg whose bytes are not a JPEG ([3259a51](https://github.com/fran2889/cbx-jackal/commit/3259a51b83f95b9ed4d9b13a42d5e227ab7e5bb7))
* remove semver regex backtracking ([#1](https://github.com/fran2889/cbx-jackal/issues/1)) ([8e8f5b4](https://github.com/fran2889/cbx-jackal/commit/8e8f5b41764dab7f40a2b6de08fa38d684e6e060))
* resolve failing tests and pyright type errors ([4f664a2](https://github.com/fran2889/cbx-jackal/commit/4f664a2ce4c2e17c23cc0bcd3ca65e8dd0246058))
* settle the intermediate as a PNG, and correct two cjxl facts it exposed ([4e96fc2](https://github.com/fran2889/cbx-jackal/commit/4e96fc298d16d02b665d9d05f37aca25de341d2f))
* spend --quality at the intermediate when downscaled, not on cjxl ([754a37c](https://github.com/fran2889/cbx-jackal/commit/754a37cd854212eac2695eff692f8504da3cb0bb))
* treat output-name collisions the way readers resolve them ([7f880b9](https://github.com/fran2889/cbx-jackal/commit/7f880b960bb75ba077e4f71135eb4248c434876c))
* use a JPEG intermediate so downscaling actually shrinks the page ([67c0cb6](https://github.com/fran2889/cbx-jackal/commit/67c0cb62a04a2c2eeb7d5eb1a574e05ed65d8ce3))


### Documentation

* add 7z installation and container-specific behaviour to README ([6e219e8](https://github.com/fran2889/cbx-jackal/commit/6e219e83c4186361cbfc5f0c62ff79a87dd77124))
* align GitHub issue and PR templates ([#2](https://github.com/fran2889/cbx-jackal/issues/2)) ([d494a5a](https://github.com/fran2889/cbx-jackal/commit/d494a5aa9c2f69c2b83bcd7d1e2149525acd70ef))
* amend the spec's container model for RAR, CB7 and 7Z inputs ([cb8a1fb](https://github.com/fran2889/cbx-jackal/commit/cb8a1fbc1dc0cd6d1ab7830b8f4e0fb07e7881ab))
* correct the directory-discovery plan status and re-verify its claims ([c64cbc9](https://github.com/fran2889/cbx-jackal/commit/c64cbc9ef5ea38345d6b8e6ff3eb7f4589d000af))
* document the commit hook and add tests that enforce it ([c477a97](https://github.com/fran2889/cbx-jackal/commit/c477a97dedf4b518973a2089633a101ebddd64f1))
* fix the per-page outcome vocabulary and where reversibility is claimed ([ae1d9bf](https://github.com/fran2889/cbx-jackal/commit/ae1d9bf011d2d663b273c1efd36e28f0ff50f2e5))
* give the preflight two severities, and make 7z the softer one ([ebdf4b1](https://github.com/fran2889/cbx-jackal/commit/ebdf4b1323b723c9a6410fdd0d1fb84c6d00ae55))
* incept epic-archive-containers into ten entries ([5ff1c17](https://github.com/fran2889/cbx-jackal/commit/5ff1c179d1f72fd5dbdc1b4ac639082fe9279dd3))
* mark 1.6 and 4.1 done ([6f3aef9](https://github.com/fran2889/cbx-jackal/commit/6f3aef95412081396d15610a9d878763a757dfbc))
* mark 4.3 done ([975aea9](https://github.com/fran2889/cbx-jackal/commit/975aea99a1db7956cf37206cc17af94c2001a621))
* mark 4.4 done ([f8e310c](https://github.com/fran2889/cbx-jackal/commit/f8e310c593d5ea70e956941b8deb7885cc8e32a7))
* mark 4.6 done ([46b2f70](https://github.com/fran2889/cbx-jackal/commit/46b2f70d4a607594aa2f2d6073ba6fb55c5130ee))
* mark entries 5,7,8,9 as done after review ([6129af2](https://github.com/fran2889/cbx-jackal/commit/6129af29e50ff4a880608f7528c8c1b88192f957))
* mark entry 5 (RAR support) as built ([d63b6d5](https://github.com/fran2889/cbx-jackal/commit/d63b6d5db2726d6c6794edb9fdcbf74fb192c6ca))
* mark entry 8 (encrypted archive refusal) as built ([802014c](https://github.com/fran2889/cbx-jackal/commit/802014cee98db39a48fa5c43dc13122855f7cce0))
* mark the four delivered entries done and narrow the container gate ([d003a7f](https://github.com/fran2889/cbx-jackal/commit/d003a7f0dae79fc47e23c291d003340bc4dafbe1))
* propose bounded page downscaling as CAP-6 ([52549c3](https://github.com/fran2889/cbx-jackal/commit/52549c390af15b3b9684c4991f682a9f857fe486))
* pull 1.16, the --format flag, with boundaries the build would guess at ([9942a5c](https://github.com/fran2889/cbx-jackal/commit/9942a5c842753bff58b53ccc3aa8e2710bd5f730))
* record why a RAR fixture cannot be made here ([4a2661c](https://github.com/fran2889/cbx-jackal/commit/4a2661c80307789eff71e5f6ea6133574df770d0))
* rule the classification gate and bound the source seam ([a81fb3d](https://github.com/fran2889/cbx-jackal/commit/a81fb3dbf95031a4ea9528184cfe91b516fb2160))
* rule the destination name and the flag namespace ([85a928a](https://github.com/fran2889/cbx-jackal/commit/85a928a514192db1b620cda8966628e621b59285))
* split the initiative into four epics and set up the ticket store ([cf76fb2](https://github.com/fran2889/cbx-jackal/commit/cf76fb20b535ad3e1122d0cda91de457c473502b))
* start entry 11 - closing end-to-end suite ([d2c5189](https://github.com/fran2889/cbx-jackal/commit/d2c5189ab6e8b267f43b6910851dafaa6519da52))
* update bounded-downscaling story plans and status ([ead1531](https://github.com/fran2889/cbx-jackal/commit/ead1531e43bbd6ee9e74b58c327b47ef2b1d309d))
