"""مولّد تلقائياً — مكتبة prediction_metrics_backtester لـ APL.

مكتبة prediction_metrics_backtesting للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prediction_metrics_backtesting، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREDICTION_METRICS_BACKTESTER_FUNCS = {
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير": "prediction_metrics_backtesting.Backtester",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_أغلق_بوسيتيون": "prediction_metrics_backtesting.Backtester.close_position",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_بروسيس_سيجنال": "prediction_metrics_backtesting.Backtester.process_signal",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_بلوت_تراد_ديستريبوتيون": "prediction_metrics_backtesting.Backtester.plot_trade_distribution",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_بلوت_دراودون_تشارت": "prediction_metrics_backtesting.Backtester.plot_drawdown_chart",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_بلوت_مونثلي_ريتورنس": "prediction_metrics_backtesting.Backtester.plot_monthly_returns",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_بلوت_يكويتي_كورف": "prediction_metrics_backtesting.Backtester.plot_equity_curve",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_جينيرات_ريبورت": "prediction_metrics_backtesting.Backtester.generate_report",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_جينيرات_فيسواليزاتيونس": "prediction_metrics_backtesting.Backtester.generate_visualizations",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_حدّث_بوسيتيونس": "prediction_metrics_backtesting.Backtester.update_positions",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_حمّل_بيانات": "prediction_metrics_backtesting.Backtester.load_data",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_شغّل_باكتيست": "prediction_metrics_backtesting.Backtester.run_backtest",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_كالكولات_بوسيتيون_حجم": "prediction_metrics_backtesting.Backtester.calculate_position_size",
    "بريديكتيون_ميتريكس_باكتيستينج_باكتيستير_كالكولات_بيرفورمانك_ميتريكس": "prediction_metrics_backtesting.Backtester.calculate_performance_metrics",
    "بريديكتيون_ميتريكس_باكتيستينج_مين": "prediction_metrics_backtesting.main",
}

PREDICTION_METRICS_BACKTESTER_CONSTS = {
}

IMPORT_MODULES = ['prediction_metrics_backtesting']
IMPORT_CHECK = r"(?<![\w.])(?:prediction_metrics_backtesting)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREDICTION_METRICS_BACKTESTER_HELP = [
    "# prediction_metrics_backtester - مكتبة prediction_metrics_backtesting للغة APL",
]

_PREDICTION_METRICS_BACKTESTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prediction_metrics_backtester_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREDICTION_METRICS_BACKTESTER_CONSTS:
        return PREDICTION_METRICS_BACKTESTER_CONSTS[word]
    if word in PREDICTION_METRICS_BACKTESTER_FUNCS:
        return PREDICTION_METRICS_BACKTESTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREDICTION_METRICS_BACKTESTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREDICTION_METRICS_BACKTESTER_TOKEN.sub(_prediction_metrics_backtester_replace, text)
