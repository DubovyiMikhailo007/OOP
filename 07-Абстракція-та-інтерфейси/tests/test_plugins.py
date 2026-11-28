import pytest

from project.task_7_9.exclaim_plugin import ExclaimPlugin
from project.task_7_9.plugin import Plugin
from project.task_7_9.plugin_manager import PluginManager
from project.task_7_9.upper_plugin import UpperPlugin


def test_cannot_create_plugin():
    with pytest.raises(TypeError):
        Plugin()


def test_run_all():
    manager = PluginManager()
    manager.register(UpperPlugin)
    manager.register(ExclaimPlugin)

    assert manager.run_all("hi") == "HI!"


def test_register_other_class_fails():
    with pytest.raises(TypeError):
        PluginManager().register(str)
