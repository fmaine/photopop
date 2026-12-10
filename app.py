__author__ = "Francois Maine"
__copyright__ = "Copyright 2020, freedom Partners"
__email__ = "fm@freedom-partners.com"

import os
import random
import flask

_pkg_dir = os.path.dirname(os.path.abspath(__file__))
_root_dir = os.path.dirname(_pkg_dir)
_images_dir = os.environ.get('PHOTOPOP_IMAGES_DIR', os.path.join(_root_dir, 'images'))
_serie = 'Divagations'
_pages = ['tarifs', 'apropos', 'bio']

app = flask.Flask(__name__,
            static_url_path='',
            static_folder=os.path.join(_pkg_dir, 'static'),
            template_folder=os.path.join(_pkg_dir, 'templates'))


@app.route("/")
def index():
    dir = os.path.join(_images_dir, _serie)
    photos = ['/images/{}/{}'.format(_serie, f) for f in os.listdir(dir) if f.endswith('.jpg')]
    random.shuffle(photos)
    return flask.render_template('carousel.html', photos=photos)

@app.route("/images/<path:filename>")
def images(filename):
    return flask.send_from_directory(_images_dir, filename)

@app.route("/Page/<name>")
def page(name):
    if name not in _pages:
        return flask.redirect('/', 302)
    return flask.render_template(name + '.html')
