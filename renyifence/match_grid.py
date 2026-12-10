"""Check comparability before any elementwise combination."""
def require_grid(grid, curve):
    if curve.grid != grid:
        raise ValueError('incompatible Rényi order grid')
