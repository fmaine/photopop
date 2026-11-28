__author__ = "Francois Maine"
__copyright__ = "Copyright 2020, freedom Partners"
__email__ = "fm@freedom-partners.com"

import os
import flask
import markdown
import markupsafe

import photopop.portfolio

_pkg_dir = os.path.dirname(os.path.abspath(__file__))
_root_dir = os.path.dirname(_pkg_dir)
_images_dir = os.environ.get('PHOTOPOP_IMAGES_DIR', os.path.join(_root_dir, 'images'))

app = flask.Flask(__name__,
            static_url_path='',
            static_folder=os.path.join(_pkg_dir, 'static'),
            template_folder=os.path.join(_pkg_dir, 'templates'))

_portfolio = photopop.portfolio.Portfolio(images_dir=_images_dir)

@app.route("/")
def index():
    return flask.render_template('carousel.html')

@app.route("/images/<path:filename>")
def images(filename):
    return flask.send_from_directory(_images_dir, filename)

@app.route("/Galerie/<name>")
def galerie(name):
    pf = _portfolio.get_collections()
    label = _portfolio.get_label(name)
    series = []
    for s in pf:
        if s['collection'] == name:
            series.append(s)
    return flask.render_template('album-list.html', series=series, label=label)

@app.route("/Album/<name>")
def album(name):
    pf = _portfolio.get_collections()
    serie = None
    for s in pf:
        if s['id'] == name:
            serie = s
            break
    if serie is None:
        flask.abort(404)
    return flask.render_template('album.html', serie=serie)

@app.route("/Page/<name>")
def page(name):
    if name not in ['tarifs', 'apropos', 'bio']:
        return flask.redirect('/', 302)
    with open(os.path.join(_pkg_dir, 'content', name + '.md'), encoding='utf-8') as f:
        content = markupsafe.Markup(markdown.markdown(f.read()))
    return flask.render_template('page-md.html', content=content)



# API Photos
@app.route("/photos/<name>", methods=['get'])
def photos(name):
    return flask.jsonify(_portfolio.get_photos(name))

# API series
@app.route("/series/", methods=['get'])
def series():
    return flask.jsonify(_portfolio.get_collections())


@app.route("/listminisites")
@app.route("/allsessions")
def list_pages():
    pages = _portfolio.get_pages()
    return flask.render_template('page-list.html',pages=pages)
