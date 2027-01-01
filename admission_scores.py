"""Past admission standards of the 資料科學系 for the three main admission routes.

Copied by hand from the official tables of 大學考試入學分發委員會 (分科測驗) and 大學甄選入學委員會
(申請入學 and 繁星推薦); the 申請入學 tables are images, so they cannot be parsed. Add a line per year.
"""

PAGE = "歷年錄取標準"
UAC = "https://www.uac.edu.tw/{0}data/{0}_result_school_data.pdf"
APPLY = "https://www.cac.edu.tw/cacportal/apply_his_report/{0}/{0}_sieve_standard/report/pict/005.png"
STAR = "https://www.cac.edu.tw/cacportal/star_his_report/{0}/{0}_result_standard/one2seven/005/{0}Standard_005.pdf"

# 學年度: (採計科目與加權, 加權總和, 錄取人數, 普通生最低錄取分數)
EXAM = {
    115: ("數學乙×1.5、公民×1、國文×1", 3.5, 63, 110.00),
    114: ("數學乙×1.5、公民×1、國文×1", 3.5, 29, 127.00),
    113: ("數學B×1.5、公民×1、國文×1", 3.5, 33, 121.00),
    112: ("數學B×1.5、英文×1.5、公民×1", 4, 69, 100.00),
    111: ("數學B×2、公民×1.5、英文×1.5、國文×1", 6, 19, 119.50),
}
# 學年度: (招生名額, 檢定標準, 通過第一階段篩選的最低級分)
APPLICATION = {
    115: (90, "英文、數學A、數學B 都要達後標", "英文 5 級分"),
    114: (65, "英文、數學B 都要達後標", "英文＋數學B 合計 17 級分"),
    113: (59, "英文、數學B 都要達後標", "英文＋數學B 合計 16 級分"),
}
# 學年度: (招生名額, 錄取人數, 學測檢定標準, 第一輪錄取標準, 第二輪錄取標準)；不含原住民外加名額
RECOMMENDATION = {
    115: (13, 11, "英文（後標 5 級分）、數學A（後標 5 級分）、數學B（後標 3 級分）三科都要通過", "在校學業成績全校排名前 26%", "前 34%"),
    114: (13, 13, "英文（後標 4 級分）、數學B（後標 4 級分）兩科都要通過", "在校學業成績全校排名前 37%", "前 19%（同分時比數學B 6 級分）"),
    113: (13, 13, "英文（後標 5 級分）、數學B（後標 4 級分）兩科都要通過", "在校學業成績全校排名前 48%", "前 10%"),
}


def admission_passages() -> list[tuple[str, str, str]]:
    """(section title, text, official source URL) for each admission route, newest year first."""
    exam = [
        f"• {year}學年度：普通生最低錄取分數 {score:g} 分（加權後滿分 {weight * 60:g}，平均每科約 {score / weight:.0f} 級分），"
        f"錄取 {count} 人，採計{subjects}"
        for year, (subjects, weight, count, score) in EXAM.items()
    ]
    application = [
        f"• {year}學年度：通過第一階段篩選的最低級分為{lowest}；檢定標準：{check}；招生名額 {places} 人"
        for year, (places, check, lowest) in APPLICATION.items()
    ]
    star = [
        f"• {year}學年度：第一輪錄取標準為{first}，第二輪為{second}；學測檢定：{check}；名額 {places} 人，錄取 {count} 人"
        for year, (places, count, check, first, second) in RECOMMENDATION.items()
    ]
    return [
        ("分科測驗（分發入學）最低錄取分數",
         "東吳大學資料科學系歷年分科測驗（考試分發）普通生最低錄取分數，來源：大學考試入學分發委員會。\n" + "\n".join(exam)
         + "\n每科滿分 60 級分，乘上加權後相加就是總分。各年度採計科目與加權不同，總分不能直接跨年比較。",
         UAC.format(max(EXAM))),
        ("申請入學（個人申請）第一階段篩選標準",
         "東吳大學資料科學系歷年大學申請入學的學測篩選標準，來源：大學甄選入學委員會。\n" + "\n".join(application)
         + "\n這是通過第一階段、可以參加第二階段審查與面試的最低級分，不是最後的錄取分數；最後是否錄取還要看第二階段成績。",
         APPLY.format(max(APPLICATION))),
        ("繁星推薦錄取標準",
         "東吳大學資料科學系歷年繁星推薦錄取標準，來源：大學甄選入學委員會。\n" + "\n".join(star)
         + "\n繁星先看學測檢定是否通過，再比在校學業成績的全校排名百分比，數字越小代表排名越前面；第一輪有缺額才進行第二輪。",
         STAR.format(max(RECOMMENDATION))),
    ]


def admission_records() -> list[dict]:
    """The passages in the format of data/scu_pages.json."""
    return [
        {"id": f"admission-{index}", "page": PAGE, "title": f"{PAGE}｜{section}",
         "url": url, "text": text, "names": [], "links": []}
        for index, (section, text, url) in enumerate(admission_passages(), 1)
    ]
