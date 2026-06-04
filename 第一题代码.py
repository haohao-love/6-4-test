"""
编程题一：从 chinamoney.com.cn 获取国债数据并保存为CSV
筛选条件：Bond Type = Treasury Bond, Issue Year = 2023
"""

import requests
import csv
import time


# 中国货币网债券信息查询接口
BASE_URL = "https://www.chinamoney.com.cn"
SEARCH_API = BASE_URL + "/ags/ms/cm-u-bond-md/BondMarketInfoListEN"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": BASE_URL + "/english/bdInfo/",
    "Accept": "application/json",
}

PAGE_SIZE = 15  # 每页条数（接口固定）
OUTPUT_FILE = "treasury_bond_2023.csv"
CSV_COLUMNS = ["ISIN", "Bond Code", "Issuer", "Bond Type", "Issue Date", "Latest Rating"]


def fetch_bond_page(page_no):
    """请求单页债券数据"""
    params = {
        "pageNo": page_no,
        "pageSize": PAGE_SIZE,
        "isin": "",
        "bondCode": "",
        "issueEnty": "",
        "bondType": "100001",       # 100001 对应 Treasury Bond（国债）
        "couponType": "",
        "issueYear": "2023",
        "rtngShrt": "",
        "bondSpclPrjctVrty": "",
    }
    resp = requests.post(SEARCH_API, headers=HEADERS, data=params, timeout=30)
    resp.raise_for_status()
    return resp.json()


def fetch_all_bonds():
    """分页获取全部数据"""
    # 先请求第一页，拿到总页数
    first_page = fetch_bond_page(1)
    page_total = first_page["data"]["pageTotal"]
    total_count = first_page["data"]["total"]
    print(f"共 {total_count} 条记录, {page_total} 页")

    all_bonds = first_page["data"]["resultList"]

    # 逐页请求剩余数据
    for page in range(2, page_total + 1):
        time.sleep(0.5)  # 间隔一下，避免请求太快
        result = fetch_bond_page(page)
        all_bonds.extend(result["data"]["resultList"])
        print(f"  已获取第 {page}/{page_total} 页, 累计 {len(all_bonds)} 条")

    return all_bonds


def parse_row(bond):
    """从原始数据中提取需要的字段"""
    return {
        "ISIN": bond.get("isin", ""),
        "Bond Code": bond.get("bondCode", ""),
        "Issuer": bond.get("entyFullName", ""),
        "Bond Type": bond.get("bondType", ""),
        "Issue Date": bond.get("issueStartDate", ""),
        "Latest Rating": bond.get("debtRtng", ""),
    }


def save_csv(bonds, filename):
    """将数据写入CSV文件"""
    rows = [parse_row(b) for b in bonds]
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已保存 {len(rows)} 条记录到 {filename}")


def main():
    bonds = fetch_all_bonds()
    save_csv(bonds, OUTPUT_FILE)


if __name__ == "__main__":
    main()
