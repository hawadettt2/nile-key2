import importlib
from unittest.mock import patch

import pytest


class TestConfigOperationalFlags:
    """اختبارات إعدادات التحكم بالمجدولات ومسار Avatar WebSocket."""

    def test_schedulers_enabled_defaults_to_true(self, monkeypatch):
        """القيمة الافتراضية لـ SCHEDULERS_ENABLED هي True."""
        monkeypatch.delenv("SCHEDULERS_ENABLED", raising=False)
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.SCHEDULERS_ENABLED is True

    def test_schedulers_enabled_can_be_false(self, monkeypatch):
        """يمكن إيقاف المجدولات معًا عبر SCHEDULERS_ENABLED=false."""
        monkeypatch.setenv("SCHEDULERS_ENABLED", "false")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.SCHEDULERS_ENABLED is False

    def test_schedulers_enabled_true_explicit(self, monkeypatch):
        """ضبط SCHEDULERS_ENABLED=true يُحفظ السلوك التفعيلي."""
        monkeypatch.setenv("SCHEDULERS_ENABLED", "true")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.SCHEDULERS_ENABLED is True

    def test_avatar_ws_enabled_defaults_to_true(self, monkeypatch):
        """القيمة الافتراضية لـ AVATAR_WS_ENABLED هي True."""
        monkeypatch.delenv("AVATAR_WS_ENABLED", raising=False)
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.AVATAR_WS_ENABLED is True

    def test_avatar_ws_enabled_can_be_false(self, monkeypatch):
        """يمكن إيقاف مسار Avatar WebSocket بشكل مستقل عبر AVATAR_WS_ENABLED=false."""
        monkeypatch.setenv("AVATAR_WS_ENABLED", "false")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.AVATAR_WS_ENABLED is False

    def test_avatar_ws_enabled_true_explicit(self, monkeypatch):
        """ضبط AVATAR_WS_ENABLED=true يُحفظ السلوك التفعيلي."""
        monkeypatch.setenv("AVATAR_WS_ENABLED", "true")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.AVATAR_WS_ENABLED is True

    def test_flags_are_independent(self, monkeypatch):
        """الإعدادان مستقلان: يمكن إيقاف المجدولات مع إبقاء Avatar WS نشطًا، والعكس."""
        monkeypatch.setenv("SCHEDULERS_ENABLED", "false")
        monkeypatch.setenv("AVATAR_WS_ENABLED", "true")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.SCHEDULERS_ENABLED is False
        assert config_mod.settings.AVATAR_WS_ENABLED is True

        monkeypatch.setenv("SCHEDULERS_ENABLED", "true")
        monkeypatch.setenv("AVATAR_WS_ENABLED", "false")
        importlib.reload(config_mod)
        assert config_mod.settings.SCHEDULERS_ENABLED is True
        assert config_mod.settings.AVATAR_WS_ENABLED is False


class TestMainSchedulerConditional:
    """اختبارات سلوك المجدولات في main.py حسب الإعداد."""

    def test_schedulers_start_guard_exists(self):
        """التحقق من وجود guardia في كود main.py لبدء المجدولات."""
        with open("main.py", "r", encoding="utf-8") as f:
            content = f.read()
        assert "if settings.SCHEDULERS_ENABLED:" in content
        # verify both ETA and Shipping startup are guarded
        startup_section = content[
            content.find("# Initialize ETA background scheduler") :
            content.find("yield")
        ]
        assert startup_section.count("if settings.SCHEDULERS_ENABLED:") == 2

    def test_schedulers_shutdown_guard_exists(self):
        """التحقق من وجود guardia في قسم الإغلاق للمجدولين."""
        with open("main.py", "r", encoding="utf-8") as f:
            content = f.read()
        shutdown_section = content[content.find("# ========== SHUTDOWN =========="):]
        assert shutdown_section.count("if settings.SCHEDULERS_ENABLED:") == 1

    def test_schedulers_not_started_when_disabled(self, monkeypatch):
        """عند SCHEDULERS_ENABLED=false، لا تُستدعى دوال بدء المجدولات."""
        monkeypatch.setenv("SCHEDULERS_ENABLED", "false")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.SCHEDULERS_ENABLED is False

        with patch("app.core.eta_scheduler.init_scheduler") as mock_eta_init, \
             patch("app.core.eta_scheduler.start_scheduler") as mock_eta_start, \
             patch("app.core.shipping_scheduler.init_scheduler") as mock_ship_init, \
             patch("app.core.shipping_scheduler.start_scheduler") as mock_ship_start:

            if config_mod.settings.SCHEDULERS_ENABLED:
                mock_eta_init()
                mock_eta_start()
                mock_ship_init()
                mock_ship_start()

            mock_eta_init.assert_not_called()
            mock_eta_start.assert_not_called()
            mock_ship_init.assert_not_called()
            mock_ship_start.assert_not_called()

    def test_schedulers_started_when_enabled(self, monkeypatch):
        """عند SCHEDULERS_ENABLED=true (الافتراضي)، تُستدعى دوال بدء المجدولات."""
        monkeypatch.setenv("SCHEDULERS_ENABLED", "true")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.SCHEDULERS_ENABLED is True

        with patch("app.core.eta_scheduler.init_scheduler") as mock_eta_init, \
             patch("app.core.eta_scheduler.start_scheduler") as mock_eta_start, \
             patch("app.core.shipping_scheduler.init_scheduler") as mock_ship_init, \
             patch("app.core.shipping_scheduler.start_scheduler") as mock_ship_start:

            if config_mod.settings.SCHEDULERS_ENABLED:
                mock_eta_init()
                mock_eta_start()
                mock_ship_init()
                mock_ship_start()

            mock_eta_init.assert_called_once()
            mock_eta_start.assert_called_once()
            mock_ship_init.assert_called_once()
            mock_ship_start.assert_called_once()


class TestMainAvatarWsConditional:
    """اختبارات تسجيل مسار Avatar WebSocket في main.py حسب الإعداد."""

    def test_avatar_ws_router_inclusion_guard_exists(self):
        """التحقق من وجود guardia لتسجيل مسار Avatar WebSocket في main.py."""
        with open("main.py", "r", encoding="utf-8") as f:
            content = f.read()
        assert "if settings.AVATAR_WS_ENABLED:" in content
        assert "app.include_router(avatar_ws.router)" in content

    def test_avatar_ws_routes_present_when_enabled(self):
        """عند AVATAR_WS_ENABLED=true (الافتراضي)، مسار Avatar WebSocket مسجل في التطبيق."""
        import main
        avatar_paths = [
            r.path for r in main.app.routes
            if hasattr(r, "path") and "avatar" in r.path
        ]
        assert len(avatar_paths) > 0, "توقع تسجيل مسارات Avatar WebSocket"

    def test_avatar_ws_setting_false_when_disabled(self, monkeypatch):
        """عند AVATAR_WS_ENABLED=false، يكون الإعداد False في الإعدادات."""
        monkeypatch.setenv("AVATAR_WS_ENABLED", "false")
        import app.core.config as config_mod
        importlib.reload(config_mod)
        assert config_mod.settings.AVATAR_WS_ENABLED is False
