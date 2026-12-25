import dask.array as da
import numpy as np

from bioio_base.transforms import reshape_data


def test_independent_channel_and_plane_selection() -> None:
    data = np.arange(2 * 4 * 5 * 3).reshape(2, 4, 5, 3)
    expected = data[1][[3, 0]][:, [4, 1, 2]].transpose(1, 0, 2)
    for source in (data, da.from_array(data, chunks=(1, 2, 3, 3))):
        result = reshape_data(source, "TCZX", "ZCX", T=1, C=[3, 0], Z=[4, 1, 2])
        np.testing.assert_array_equal(result, expected)


def test_repeated_indices_after_dropping_time() -> None:
    data = np.arange(2 * 4 * 5).reshape(2, 4, 5)
    result = reshape_data(data, "TCZ", "CZ", T=0, Z=[2, 0, 2])
    np.testing.assert_array_equal(result, data[0][:, [2, 0, 2]])
