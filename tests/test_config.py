# -*- coding: utf-8 -*-
import pytest

from myflaskapp.app import create_app
from myflaskapp.settings import ProdConfig, DevConfig


@pytest.fixture
def prod_env(monkeypatch):
    monkeypatch.setenv('DATABASE_URL', 'sqlite://')
    monkeypatch.setenv('MYFLASKAPP_SECRET', 'a-real-secret')


def test_production_refuses_to_start_without_a_secret(prod_env, monkeypatch):
    monkeypatch.delenv('MYFLASKAPP_SECRET')
    with pytest.raises(RuntimeError):
        create_app(ProdConfig)


def test_production_config(prod_env):
    app = create_app(ProdConfig)
    assert app.config['ENV'] == 'prod'
    assert app.config['DEBUG'] is False
    assert app.config['DEBUG_TB_ENABLED'] is False
    assert app.config['ASSETS_DEBUG'] is False


def test_dev_config():
    app = create_app(DevConfig)
    assert app.config['ENV'] == 'dev'
    assert app.config['DEBUG'] is True
    assert app.config['ASSETS_DEBUG'] is True
