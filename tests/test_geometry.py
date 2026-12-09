"""Tests for finn_py.geometry."""
import numpy as np
import pytest
from shapely.geometry import LineString, MultiPolygon, Polygon, box

from finn_py import geometry


def test_spheroidal_area_of_one_degree_box_at_equator():
    # A 1 x 1 degree box at the equator is about 12,309 km2 on WGS84.
    area = geometry.spheroidal_area_km2(box(0, 0, 1, 1))
    assert area == pytest.approx(12309, rel=1e-3)


def test_spheroidal_area_does_not_depend_on_ring_orientation():
    ccw = Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])
    cw = Polygon([(0, 0), (0, 1), (1, 1), (1, 0)])
    assert geometry.spheroidal_area_km2(ccw) == pytest.approx(
        geometry.spheroidal_area_km2(cw))


def test_spheroidal_area_of_empty_or_none_is_zero():
    assert geometry.spheroidal_area_km2(None) == 0.0
    assert geometry.spheroidal_area_km2(Polygon()) == 0.0


def test_spheroidal_area_vec_matches_scalar():
    geoms = [box(0, 0, 1, 1), box(10, 60, 11, 61), Polygon()]
    out = geometry.spheroidal_area_km2_vec(geoms)
    expected = [geometry.spheroidal_area_km2(g) for g in geoms]
    np.testing.assert_allclose(out, expected)


def test_lat_lon_box():
    b = geometry.lat_lon_box(10.0, 20.0, 0.5, 0.25)
    assert b.bounds == (9.5, 19.75, 10.5, 20.25)


def test_make_pixel_dxdy_without_pixel_size_uses_fire_box():
    lat = np.array([0.0, 60.0])
    size = np.array([1.0, 1.0])
    out = geometry.make_pixel_dxdy(lat, size)
    np.testing.assert_allclose(out["pix_dx"], out["fire_dx"])
    np.testing.assert_allclose(out["pix_dy"], out["fire_dy"])
    # At 60 degrees, cos(lat) = 0.5, so dx doubles and dy stays the same.
    assert out["fire_dx"][1] == pytest.approx(2 * out["fire_dx"][0])
    assert out["fire_dy"][1] == pytest.approx(out["fire_dy"][0])


def test_make_pixel_dxdy_with_pixel_size():
    lat = np.array([0.0])
    out = geometry.make_pixel_dxdy(
        lat, np.array([1.0]),
        pix_scan_km=np.array([2.0]), pix_track_km=np.array([3.0]),
        pixfac=1.0)
    assert out["pix_dx"][0] == pytest.approx(2 * out["fire_dx"][0])
    assert out["pix_dy"][0] == pytest.approx(3 * out["fire_dy"][0])


def test_fill_small_holes_removes_small_hole_and_keeps_large_hole():
    small = [(1, 1), (1.1, 1), (1.1, 1.1), (1, 1.1)]
    large = [(5, 5), (8, 5), (8, 8), (5, 8)]
    poly = Polygon([(0, 0), (10, 0), (10, 10), (0, 10)], holes=[small, large])
    out = geometry.fill_small_holes(poly, area_threshold_deg2=1.0)
    assert len(out.interiors) == 1
    assert Polygon(out.interiors[0]).area == pytest.approx(9.0)


def test_fill_small_holes_on_multipolygon():
    hole = [(1, 1), (1.1, 1), (1.1, 1.1), (1, 1.1)]
    a = Polygon([(0, 0), (2, 0), (2, 2), (0, 2)], holes=[hole])
    b = box(5, 5, 6, 6)
    out = geometry.fill_small_holes(MultiPolygon([a, b]), 1.0)
    assert out.area == pytest.approx(5.0)


def test_polsby_popper():
    assert geometry.polsby_popper(box(0, 0, 1, 1)) == pytest.approx(np.pi / 4)
    circle = box(0, 0, 1, 1).centroid.buffer(1, quad_segs=256)
    assert geometry.polsby_popper(circle) == pytest.approx(1.0, rel=1e-3)
    assert geometry.polsby_popper(None) == 0.0
    assert geometry.polsby_popper(LineString([(0, 0), (1, 1)])) == 0.0
