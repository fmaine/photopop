__author__ = "Francois Maine"
__copyright__ = "Copyright 2020, freedom Partners"
__email__ = "fm@freedom-partners.com"

import os
import json

# Préfixe des URL web ; correspond à la route Flask /images/<path>
_WEB_PREFIX = 'images'


class Portfolio():

    def __init__(self, images_dir=None):
        self._images_dir = images_dir or os.environ.get('PHOTOPOP_IMAGES_DIR', 'images')
        self._pages_dir = os.environ.get('PHOTOPOP_PAGES_DIR', 'sessions')

    def _is_safe_collection_id(self, id):
        base = os.path.realpath(self._images_dir)
        candidate = os.path.realpath(os.path.join(self._images_dir, id))
        return os.path.commonpath([base, candidate]) == base

    def _web_path(self, serie_id, filename):
        return '{}/{}/{}'.format(_WEB_PREFIX, serie_id, filename)

    def get_photos(self, id):
        result = []
        if not self._is_safe_collection_id(id):
            return result
        dir = os.path.join(self._images_dir, id)
        if not os.path.isdir(dir):
            return result
        for filename in sorted(os.listdir(dir)):
            if self.is_jpeg(os.path.join(dir, filename)):
                result.append(self._web_path(id, filename))
        return result

    def get_pages(self):
        pages = []
        root = self._pages_dir
        for dir in os.listdir(root):
            if os.path.isdir(os.path.join(root, dir)):
                pages.append(dir)
        return sorted(pages)

    def get_collections(self):
        series = []
        root = self._images_dir
        for dir in sorted(os.listdir(root)):
            path = os.path.join(root, dir)
            serie_json = os.path.join(path, 'serie.json')
            if not os.path.isfile(serie_json):
                continue
            with open(serie_json) as json_file:
                serie = json.load(json_file)
            serie['photos'] = []
            for file in sorted(os.listdir(path)):
                if self.is_jpeg(os.path.join(path, file)):
                    serie['photos'].append({
                        'id': file,
                        'url': self._web_path(dir, file),
                        'collection': serie.get('collection', dir),
                    })
            series.append(serie)
        return series

    def get_label(self, name):
        if name == 'Divagations':
            return 'Divagations Pigalliennes et Lointaines'
        elif name == 'UnSoir':
            return 'Rencontres d\'un soir'
        else:
            return ''

    def is_jpeg(self, filename):
        return len(filename) > 3 and filename[-4:] == '.jpg'
