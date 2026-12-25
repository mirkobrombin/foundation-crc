# crc

Cyclic redundancy checks of any kind from 8 to 64 bits, and Adler-32, for Foundation programs that
find damaged data.

- `Sum` returns the check of some bytes. `New` starts one over data that comes in parts, with
  `Write`, `WriteBytes`, `WriteText` and `Sum`.
- `CRC32` (zip, gzip, PNG), `CRC32C` (iSCSI, ext4), `BZIP2`, `XZ`, `ECMA`, `ARC`, `Modbus`, `XMODEM`,
  `X25`, `CCITT`, `SMBus` and `OneWire` are the known ones.
- `Algorithm` describes any other, with the names of the
  [catalogue](https://reveng.sourceforge.io/crc-catalogue/) of Greg Cook.
- `Adler32` is the checksum of zlib.

These checks find damage, not attacks. Use `sha2` where that matters.

## Use

```
dependency crc ^0.1.0 registry foundation
```

```foundation
import crc
import octets

fn isWhole(part octets.Octets, check u64) bool {
    crc.Sum(part, crc.CRC32()) == check
}

fn printer() crc.Algorithm {
    crc.Algorithm { Width = 16 Poly = 0x3D65 Reflected = true XorOut = 0xFFFF }
}
```

The tests compare with the values of the catalogue and with checks that `gen/main.py` computes bit by
bit from the definition.

## License

MIT OR Apache-2.0.
