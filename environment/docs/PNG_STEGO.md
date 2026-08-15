# PNG Steganography Spec

The hidden payload is injected into a custom ancillary chunk. Due to intentional corruption by the threat actor, standard libraries like libpng will reject the file. Manual byte offset extraction using memory fault tracing is necessary.