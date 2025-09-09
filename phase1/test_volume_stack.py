import numpy as np
from pathlib import Path
from imageio.v2 import imwrite
from src.volume import stack_slices

def _save_fake_slices(tmpdir, names):
    p = Path(tmpdir)
    for i, name in enumerate(names):
        img = np.full((4, 4), i, dtype=np.uint8)  # encode index in pixel value
        imwrite(p / name, img)
    return p

def test_stack_slices_sorted_by_name(tmp_path):
    # Intentionally out of order to test sorting
    names = ["slice_002.png", "slice_000.png", "slice_001.png"]
    folder = _save_fake_slices(tmp_path, names)
    vol = stack_slices(folder, pattern="*.png")
    assert vol.shape == (3, 4, 4)
    # Check stacking order: 000, 001, 002 -> pixel means 0,1,2
    means = [vol[i].mean() for i in range(vol.shape[0])]
    assert means == [0, 1, 2]

def test_stack_slices_raises_on_empty_dir(tmp_path):
    folder = Path(tmp_path)
    try:
        stack_slices(folder, pattern="*.png")
        assert False, "Expected ValueError for no slices"
    except ValueError:
        pass

