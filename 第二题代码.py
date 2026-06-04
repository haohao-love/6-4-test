"""
编程题二：自定义正则匹配函数 reg_search
"""

import re


def reg_search(text, regex_list):
    """
    自定义正则匹配函数
    参数:
        text: 要匹配的文本内容
        regex_list: 匹配规则列表，每个元素是一个字典，{字段名: 正则表达式}
    返回:
        匹配结果列表
    """
    results = []
    for item in regex_list:
        # 每个item是一个字典，里面每个key对应一条匹配规则
        matched = {}
        for key, pattern in item.items():
            m = re.search(pattern, text)
            if m:
                groups = m.groups()
                if len(groups) == 0:
                    # 没有用括号分组，返回整个匹配到的内容
                    matched[key] = m.group(0)
                elif len(groups) == 1:
                    # 一个分组，直接返回分组内容
                    matched[key] = groups[0]
                else:
                    # 多个分组，返回列表
                    matched[key] = list(groups)
            else:
                matched[key] = None
        results.append(matched)
    return results


if __name__ == "__main__":
    text = """
标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份
有限公司股票（股票代码：600900.SH，股票简称：长江电力）的可交换公司债
券。
换股期限：本期可交换公司债券换股期限自可交换公司债券发行结束
之日满 12 个月后的第一个交易日起至可交换债券到期日止，即 2023 年 6 月 2
日至 2027 年 6 月 1 日止。
"""

    # 定义匹配规则
    # 标的证券：匹配"股票代码："后面的代码
    # 换股期限：匹配起止日期中的年月日
    regex_list = [{
        "标的证券": r"股票代码[：:]\s*(\d+\.\w+)",
        "换股期限": r"(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日\s*至\s*(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日",
    }]

    result = reg_search(text, regex_list)

    # 把日期的年月日拼成标准格式
    for item in result:
        dates = item.get("换股期限")
        if dates and len(dates) == 6:
            item["换股期限"] = [
                dates[0] + "-" + dates[1].zfill(2) + "-" + dates[2].zfill(2),
                dates[3] + "-" + dates[4].zfill(2) + "-" + dates[5].zfill(2),
            ]

    print(result)
