"""Geometry contracts for the local solid-figure presets.

These tests inspect the generated SVG itself (vertex coordinates, edge
endpoints, face rectangles, arcs and labels), not only the preset names.
"""
import math, re, sys, unittest, xml.etree.ElementTree as ET
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from figures import FIGURES, render_figure
from build import build

NEW = ['cube', 'cuboid', 'cube-net', 'cuboid-net', 'cylinder', 'sphere']
SOLIDS = [('cube', (1.0, 1.0, 1.0)), ('cuboid', (2.0, 1.5, 1.0))]
NETS = [('cube-net', (1.0, 1.0, 1.0)), ('cuboid-net', (2.0, 1.5, 1.0))]
LEGACY = ['projection', 'negative-projection', 'quadratic', 'restricted-quadratic', 'derivative',
          'fraction-bar', 'triangle-angles', 'triangle-question', 'object-pairing-3-2',
          'object-pairing-2-5', 'number-bond-5', 'number-bond-6', 'number-bond-7',
          'number-bond-6-question', 'number-bond-7-question']
FACE_ZH = {'front': '前面', 'back': '后面', 'left': '左面', 'right': '右面', 'top': '上面', 'bottom': '下面'}


def local(e):
    return e.tag.split('}')[-1]


def root(svg):
    return ET.fromstring(svg)


def text_nodes(svg):
    return [e for e in root(svg).iter() if local(e) == 'text']


def visible_text(svg):
    return ' | '.join(''.join(e.itertext()) for e in text_nodes(svg))


def figure_group(svg, name):
    for e in root(svg).iter():
        if e.get('data-figure') == name:
            return e
    raise AssertionError(f'missing figure group {name}')


def path_xy(d):
    m = re.fullmatch(r'M([0-9.]+) ([0-9.]+) L([0-9.]+) ([0-9.]+)', d)
    if not m:
        raise AssertionError(f'not a two-point path: {d}')
    return (float(m.group(1)), float(m.group(2))), (float(m.group(3)), float(m.group(4)))


def vertical_path(d):
    m = re.fullmatch(r'M([0-9.]+) ([0-9.]+) V([0-9.]+)', d)
    if not m:
        raise AssertionError(f'not a vertical generator: {d}')
    return tuple(float(x) for x in m.groups())


class SolidTests(unittest.TestCase):
    def check_box(self, name, dims):
        zh = render_figure(name, 'test', 'zh-CN')
        g = figure_group(zh, name)
        W, H, D = dims
        self.assertEqual(tuple(float(x) for x in g.get('data-dims').split(',')), dims)
        scale, ox, oy, q = (float(g.get('data-scale')), float(g.get('data-origin-x')),
                            float(g.get('data-origin-y')), float(g.get('data-q')))
        self.assertAlmostEqual(q, math.sqrt(2) / 4, places=6)

        vertex_nodes = [e for e in g.iter() if e.get('data-vertex') is not None]
        self.assertEqual(len(vertex_nodes), 8)
        coords, pixels = {}, {}
        for v in vertex_nodes:
            vid = v.get('data-vertex')
            coords[vid] = (float(v.get('data-vx')), float(v.get('data-vy')), float(v.get('data-vz')))
            pixels[vid] = (float(v.get('data-px')), float(v.get('data-py')))
            # The generated pixel position obeys the documented affine projection.
            self.assertAlmostEqual(pixels[vid][0], ox + scale * (coords[vid][0] + q * coords[vid][2]), delta=0.02)
            self.assertAlmostEqual(pixels[vid][1], oy - scale * (coords[vid][1] + q * coords[vid][2]), delta=0.02)
            for c, d in zip(coords[vid], dims):
                self.assertIn(c, (0.0, d))
        expected_vertices = {(x, y, z) for x in (0.0, W) for y in (0.0, H) for z in (0.0, D)}
        self.assertEqual(set(coords.values()), expected_vertices)
        self.assertEqual(len(set(pixels.values())), 8, 'projected vertices must be distinct')

        edges = [e for e in g.iter() if e.get('data-edge') is not None]
        self.assertEqual(len(edges), 12)
        seen, degree = set(), {vid: 0 for vid in coords}
        visible_faces = set(g.get('data-visible-faces').split(','))
        self.assertEqual(visible_faces, {'front', 'right', 'top'})
        for e in edges:
            a, b = e.get('data-a'), e.get('data-b')
            key = tuple(sorted((a, b)))
            self.assertNotIn(key, seen, f'duplicate edge {key}')
            seen.add(key)
            degree[a] += 1
            degree[b] += 1
            differing = [i for i in range(3) if coords[a][i] != coords[b][i]]
            self.assertEqual(len(differing), 1, f'edge {key} is not a true box edge')
            self.assertAlmostEqual(float(e.get('data-length3')), abs(coords[a][differing[0]] - coords[b][differing[0]]))
            p1, p2 = path_xy(e.get('d'))
            self.assertEqual(p1, pixels[a])
            self.assertEqual(p2, pixels[b])
            adjacent = set(e.get('data-adjacent').split(','))
            self.assertEqual(len(adjacent), 2)
            is_visible = e.get('data-visible') == 'true'
            self.assertEqual(is_visible, bool(adjacent & visible_faces), f'visibility convention failed for {key}')
            if is_visible:
                self.assertIn('solid-edge', e.get('class'))
                self.assertIsNone(e.get('stroke-dasharray'))
            else:
                self.assertIn('hidden-edge', e.get('class'))
                self.assertEqual(e.get('stroke-dasharray'), '8 7')
        self.assertEqual(set(degree.values()), {3}, 'every box vertex must have degree 3')

        hidden = [e for e in edges if e.get('data-visible') == 'false']
        self.assertEqual(len(hidden), 3)
        hidden_vertex = g.get('data-hidden-vertex')
        self.assertEqual(hidden_vertex, '001')
        self.assertEqual(coords[hidden_vertex], (0.0, 0.0, D))
        self.assertTrue(all(hidden_vertex in (e.get('data-a'), e.get('data-b')) for e in hidden))

        polygons = [e for e in g.iter() if local(e) == 'polygon' and e.get('data-face') is not None]
        self.assertEqual({e.get('data-face') for e in polygons}, visible_faces)
        self.assertEqual(len(polygons), 3, 'only three faces may be drawn as visible faces')
        for e in polygons:
            self.assertTrue(e.get('fill-opacity'))

        labels = visible_text(zh)
        for face in FACE_ZH.values():
            self.assertIn(face, labels)
        self.assertIn('不可见面', labels)
        self.assertIn('投影长度', labels)
        self.assertIsNone(re.search(r'\d', root(zh).get('aria-label')), 'aria must not print a count answer')

        en = render_figure(name, 'test', 'en')
        self.assertIsNone(re.search(r'[\u3400-\u9fff]', en))
        en_labels = visible_text(en)
        for face in ('Front', 'Back', 'Left', 'Right', 'Top', 'Bottom'):
            self.assertIn(face, en_labels)
        self.assertIn('Hidden faces', en_labels)
        self.assertIn('not to scale', en_labels)

    def test_cube_geometry(self):
        self.check_box('cube', (1.0, 1.0, 1.0))

    def test_cuboid_geometry(self):
        self.check_box('cuboid', (2.0, 1.5, 1.0))

    def check_net(self, name, dims):
        for lang in ('zh-CN', 'en', 'en-GB'):
            svg = render_figure(name, 'test', lang)
            g = figure_group(svg, name)
            W, H, D = dims
            self.assertEqual(tuple(float(x) for x in g.get('data-dims').split(',')), dims)
            unit = float(g.get('data-unit'))
            groups = [e for e in g.iter() if local(e) == 'g' and e.get('data-face') is not None]
            self.assertEqual(len(groups), 6)
            faces = {}
            for fg in groups:
                rect = next(c for c in fg if local(c) == 'rect')
                f = fg.get('data-face')
                faces[f] = {
                    'x': float(rect.get('x')), 'y': float(rect.get('y')),
                    'w': float(rect.get('width')), 'h': float(rect.get('height')),
                    'dw': float(fg.get('data-w')), 'dh': float(fg.get('data-h')),
                    'opposite': fg.get('data-opposite'),
                    'text': ''.join(t for t in fg.itertext() if t.strip()),
                }
                self.assertAlmostEqual(faces[f]['w'], faces[f]['dw'] * unit, places=2)
                self.assertAlmostEqual(faces[f]['h'], faces[f]['dh'] * unit, places=2)
                self.assertEqual(faces[f]['x'], float(fg.get('data-x')))
                self.assertEqual(faces[f]['y'], float(fg.get('data-y')))
                if lang == 'zh-CN':
                    self.assertIn(FACE_ZH[f], faces[f]['text'])
            self.assertEqual(set(faces), set(FACE_ZH))
            for a, b in (('front', 'back'), ('left', 'right'), ('top', 'bottom')):
                self.assertEqual(faces[a]['opposite'], b)
                self.assertEqual(faces[b]['opposite'], a)
                self.assertEqual((faces[a]['dw'], faces[a]['dh']), (faces[b]['dw'], faces[b]['dh']))
                self.assertEqual((faces[a]['w'], faces[a]['h']), (faces[b]['w'], faces[b]['h']))
            if name == 'cube-net':
                self.assertEqual(len({(f['w'], f['h']) for f in faces.values()}), 1, 'cube net needs six equal squares')

            # Rectangles may share an edge but never overlap with positive area.
            names = list(faces)
            for i, a in enumerate(names):
                for b in names[i + 1:]:
                    fa, fb = faces[a], faces[b]
                    ox = min(fa['x'] + fa['w'], fb['x'] + fb['w']) - max(fa['x'], fb['x'])
                    oy = min(fa['y'] + fa['h'], fb['y'] + fb['h']) - max(fa['y'], fb['y'])
                    self.assertFalse(ox > 0.01 and oy > 0.01, f'{a} overlaps {b}')

            # Connectivity and fold consistency from actual shared edges.
            adjacency = {f: set() for f in faces}
            for i, a in enumerate(names):
                for b in names[i + 1:]:
                    fa, fb = faces[a], faces[b]
                    ox = min(fa['x'] + fa['w'], fb['x'] + fb['w']) - max(fa['x'], fb['x'])
                    oy = min(fa['y'] + fa['h'], fb['y'] + fb['h']) - max(fa['y'], fb['y'])
                    shared = None
                    if abs((fa['x'] + fa['w']) - fb['x']) < 0.01 or abs((fb['x'] + fb['w']) - fa['x']) < 0.01:
                        if oy > 0.01:
                            shared = oy
                    elif abs((fa['y'] + fa['h']) - fb['y']) < 0.01 or abs((fb['y'] + fb['h']) - fa['y']) < 0.01:
                        if ox > 0.01:
                            shared = ox
                    if shared is not None:
                        adjacency[a].add(b)
                        adjacency[b].add(a)
                        common = ({fa['dw'], fa['dh']} & {fb['dw'], fb['dh']})
                        self.assertTrue(common, f'{a}/{b} share no dimension')
                        self.assertTrue(any(abs(shared / unit - c) < 0.01 for c in common),
                                        f'{a}/{b} shared edge is not a fold-consistent dimension')
            reached, stack = set(), ['front']
            while stack:
                f = stack.pop()
                if f not in reached:
                    reached.add(f)
                    stack.extend(adjacency[f] - reached)
            self.assertEqual(reached, set(faces), 'net must be connected')
            self.assertTrue(all(adjacency[f] for f in faces), 'every net face must be hinged')

            labels = visible_text(svg)
            self.assertIsNone(re.search(r'\d', root(svg).get('aria-label')))
            if lang == 'zh-CN':
                for face in FACE_ZH.values():
                    self.assertIn(face, labels)
                self.assertIn('平面展开图', labels)
                self.assertIn('不是同时可见的面', labels)
            else:
                self.assertIsNone(re.search(r'[\u3400-\u9fff]', svg))
                for face in ('Front', 'Back', 'Left', 'Right', 'Top', 'Bottom'):
                    self.assertIn(face, labels)
                self.assertIn('Flat net', labels)
                self.assertIn('not faces seen all at once', labels)

    def test_cube_net(self):
        self.check_net('cube-net', (1.0, 1.0, 1.0))

    def test_cuboid_net(self):
        self.check_net('cuboid-net', (2.0, 1.5, 1.0))

    def test_cylinder_geometry(self):
        zh = render_figure('cylinder', 'test', 'zh-CN')
        g = figure_group(zh, 'cylinder')
        top = next(e for e in g.iter() if e.get('data-base') == 'top')
        rear = next(e for e in g.iter() if e.get('data-arc') == 'rear')
        front = next(e for e in g.iter() if e.get('data-arc') == 'front')
        cx, top_y, bottom_y = float(g.get('data-cx')), float(g.get('data-top-y')), float(g.get('data-bottom-y'))
        rx, ry = float(g.get('data-rx')), float(g.get('data-ry'))
        for e in (top, rear, front):
            self.assertEqual(float(e.get('data-cx')), cx)
            self.assertEqual(float(e.get('data-rx')), rx)
            self.assertEqual(float(e.get('data-ry')), ry)
        self.assertEqual(float(top.get('data-cy')), top_y)
        self.assertEqual(float(rear.get('data-cy')), bottom_y)
        self.assertEqual(float(front.get('data-cy')), bottom_y)
        self.assertGreater(rx, 0)
        self.assertGreater(ry, 0)
        self.assertNotEqual(rx, ry, 'a circle seen obliquely must project to a non-circular ellipse')

        left = next(e for e in g.iter() if e.get('data-generator') == 'left')
        right = next(e for e in g.iter() if e.get('data-generator') == 'right')
        lx, ly1, ly2 = vertical_path(left.get('d'))
        rxv, ry1, ry2 = vertical_path(right.get('d'))
        self.assertEqual((lx, ly1, ly2), (cx - rx, top_y, bottom_y))
        self.assertEqual((rxv, ry1, ry2), (cx + rx, top_y, bottom_y))
        self.assertEqual((ly1, ly2), (ry1, ry2), 'side generators must be parallel')

        self.assertIn('hidden-edge', rear.get('class'))
        self.assertEqual(rear.get('stroke-dasharray'), '8 7')
        self.assertTrue(rear.get('d').startswith(f'M{int(cx - rx)} {int(bottom_y)} A{int(rx)} {int(ry)}'))
        self.assertIn('solid-edge', front.get('class'))
        self.assertIsNone(front.get('stroke-dasharray'))
        self.assertTrue(front.get('d').startswith(f'M{int(cx + rx)} {int(bottom_y)} A{int(rx)} {int(ry)}'))

        self.assertFalse([e for e in g.iter() if local(e) == 'rect'], 'cylinder has no flat rectangular side')
        self.assertFalse([e for e in g.iter() if e.get('data-vertex') is not None], 'cylinder has no countable vertices')
        labels = visible_text(zh)
        for label in ('上底面', '下底面', '侧面', '椭圆', '投影', '曲面'):
            self.assertIn(label, labels)
        self.assertIsNone(re.search(r'\d', root(zh).get('aria-label')))

        en = render_figure('cylinder', 'test', 'en')
        self.assertIsNone(re.search(r'[\u3400-\u9fff]', en))
        en_labels = visible_text(en)
        for label in ('Top base', 'Bottom base', 'Curved side', 'Ellipses', 'projections', 'not a flat rectangle', 'hidden arc'):
            self.assertIn(label, en_labels)

    def test_sphere_geometry(self):
        zh = render_figure('sphere', 'test', 'zh-CN')
        g = figure_group(zh, 'sphere')
        circle = next(e for e in g.iter() if e.get('data-shape') == 'silhouette')
        self.assertEqual(local(circle), 'circle')
        cx, cy, r = float(circle.get('cx')), float(circle.get('cy')), float(circle.get('r'))
        self.assertGreater(r, 0)
        self.assertIsNone(circle.get('stroke'), 'the silhouette is not a physical edge')
        grad_id = circle.get('fill')
        self.assertTrue(grad_id.startswith('url(#'))
        gradient = next(e for e in root(zh).iter() if local(e) == 'radialGradient' and e.get('id') == grad_id[5:-1])
        self.assertGreaterEqual(len([e for e in gradient if local(e) == 'stop']), 2)
        helper = next(e for e in g.iter() if e.get('data-helper') == 'true')
        self.assertIn('leader', helper.get('class'))
        self.assertNotIn('solid-edge', helper.get('class'))
        self.assertFalse([e for e in g.iter() if local(e) in ('rect', 'polygon')], 'sphere has no polygonal faces')
        self.assertFalse([e for e in g.iter() if e.get('data-vertex') is not None], 'sphere has no countable vertices')
        labels = visible_text(zh)
        for label in ('曲面', '球面', '轮廓', '平面圆盘', '不是棱'):
            self.assertIn(label, labels)
        self.assertIsNone(re.search(r'\d', root(zh).get('aria-label')))
        en = render_figure('sphere', 'test', 'en')
        self.assertIsNone(re.search(r'[\u3400-\u9fff]', en))
        en_labels = visible_text(en)
        for label in ('Curved surface', 'Sphere surface is curved', 'flat disc', 'Silhouette', 'not edges'):
            self.assertIn(label, en_labels)

    def test_all_new_labels_inside_viewbox(self):
        for name in NEW:
            for lang in ('zh-CN', 'en', 'en-GB'):
                r = root(render_figure(name, 'test', lang))
                x0, y0, width, height = [float(x) for x in r.get('viewBox').split()]
                for t in r.iter():
                    if local(t) != 'text':
                        continue
                    x, y = float(t.get('x')), float(t.get('y'))
                    self.assertGreaterEqual(x, x0)
                    self.assertLessEqual(x, x0 + width)
                    self.assertGreaterEqual(y, y0 + 4)
                    self.assertLessEqual(y, y0 + height - 4)

    def test_new_presets_in_build_and_schema(self):
        self.assertTrue(set(NEW).issubset(FIGURES))
        for name in NEW:
            d = {'title': 'Fixture', 'series': 'Fixture', 'stage': 'middle-school', 'language': 'zh-CN',
                 'platform': 'xiaohongshu',
                 'cards': [{'layout': 'concept', 'title': 'Fixture', 'figure': name, 'caption': 'Fixture caption'}]}
            html = build(d)
            self.assertIn('<figure class="figure">', html)
            self.assertIn('viewBox="0 0 760 480"', html)
            self.assertIn(f'data-figure="{name}"', html)

    def test_legacy_figures_still_present(self):
        self.assertTrue(set(LEGACY).issubset(FIGURES))
        self.assertIn('M160 330 L520 90', FIGURES['projection']('test'))
        self.assertIn('M395 310 L110 120', FIGURES['negative-projection']('test'))
        self.assertIn('cx="484" cy="326"', FIGURES['restricted-quadratic']('test'))
        self.assertIn('cx="375" cy="325"', FIGURES['derivative']('test'))
        self.assertEqual(FIGURES['fraction-bar']('test').count('<rect '), 4)
        self.assertIn('80°', FIGURES['triangle-angles']('test'))
        self.assertIn('>?</text>', FIGURES['triangle-question']('test'))


if __name__ == '__main__':
    unittest.main()
