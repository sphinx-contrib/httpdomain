import subprocess
import sys


def test_endpoint_reference_without_latex_routing_table(tmp_path):
    source = tmp_path / 'src'
    source.mkdir()
    (source / 'conf.py').write_text(
        "project = 'Example'\n"
        "extensions = ['sphinxcontrib.httpdomain']\n"
        "latex_domain_indices = ['py-modindex']\n",
        encoding='utf-8',
    )
    (source / 'index.rst').write_text(
        'Example\n=======\n\n'
        '.. py:module:: example\n\n'
        '.. http:get:: /users\n\n'
        'See :http:get:`/users`.\n',
        encoding='utf-8',
    )

    output = tmp_path / 'latex'
    subprocess.run(
        [sys.executable, '-m', 'sphinx', '-q', '-W', '-n', '-b', 'latex',
         str(source), str(output)],
        check=True,
    )
    tex = next(output.glob('*.tex')).read_text(encoding='utf-8')
    assert 'HTTP Routing Table' not in tex
    assert 'Python Module Index' in tex
    assert r'\label{\detokenize{index:get--users}}' in tex
    assert r'\hyperref[\detokenize{index:get--users}]' in tex
