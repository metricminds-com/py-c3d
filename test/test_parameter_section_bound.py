''' Purpose for this file:
    Verify the parameter section is read completely when the declared
    parameter block count understates the section's true span. Some writers
    (observed: OptiTrack Motive) declare fewer blocks than the section
    occupies, and the single-byte count saturates at 255 for files with
    larger sections (e.g. 10k+ point labels) - parameters stored beyond the
    declared count (such as POINT:UNITS) were silently dropped. The reader
    now widens the bound to the span implied by the header's data block.
'''
import io
import struct
import unittest
import c3d
from test.zipload import Zipload
from test.base import Base


def _parameter_signature(reader):
    ''' Map of GROUP:PARAM -> raw parameter bytes, for parse equality. '''
    signature = {}
    for gname, group in reader.group_items():
        for pname, param in group.param_items():
            signature['%s:%s' % (gname, pname)] = param.bytes_data
    return signature


def _doctor_declared_block_count(data, declared_blocks):
    ''' Overwrite the parameter section's block count byte. '''
    buf = bytearray(data)
    param_block = buf[0]
    buf[(param_block - 1) * 512 + 2] = declared_blocks
    return bytes(buf)


class ParameterSectionBound(Base):
    ZIP = 'sample01.zip'
    INTEL_FILE = 'Eb015pi.c3d'

    def test_underdeclared_block_count_reads_all_parameters(self):
        data = Zipload._get(self.ZIP, self.INTEL_FILE).read()
        reference = _parameter_signature(c3d.Reader(io.BytesIO(data)))
        # Sanity: the reference file's parameter section spans several blocks.
        param_block = data[0]
        declared = data[(param_block - 1) * 512 + 2]
        assert declared > 2, 'fixture parameter section unexpectedly small'

        doctored = _doctor_declared_block_count(data, 2)
        truncated_read = _parameter_signature(c3d.Reader(io.BytesIO(doctored)))
        assert truncated_read == reference, (
            'parameters lost with under-declared block count: missing %s' %
            sorted(set(reference) - set(truncated_read)))

    def test_declared_block_count_of_one_reads_all_parameters(self):
        # The pathological floor: everything beyond the first 512 bytes of
        # the section depends on the data-block bound.
        data = Zipload._get(self.ZIP, self.INTEL_FILE).read()
        reference = _parameter_signature(c3d.Reader(io.BytesIO(data)))
        doctored = _doctor_declared_block_count(data, 1)
        assert _parameter_signature(c3d.Reader(io.BytesIO(doctored))) == reference

    def test_consistent_files_unchanged(self):
        # Files whose declared count matches the true span must parse
        # exactly as before.
        data = Zipload._get(self.ZIP, self.INTEL_FILE).read()
        param_block = data[0]
        declared = data[(param_block - 1) * 512 + 2]
        data_block = struct.unpack('<H', data[16:18])[0]
        assert declared == data_block - param_block
        signature = _parameter_signature(c3d.Reader(io.BytesIO(data)))
        assert 'POINT:UNITS' in signature


if __name__ == '__main__':
    unittest.main()
