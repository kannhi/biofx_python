#!/usr/bin/env python3
"""
Author : kannohina <kannohina@localhost>
Date   : 2025-08-29
Purpose: Rock the Casbah
"""

# 引数用
import argparse
# 正規表現用
import re
from typing import NamedTuple, TextIO


class Args(NamedTuple):
    dna: str

# --------------------------------------------------
def get_args() -> Args:

    parser = argparse.ArgumentParser(
        description='Rock the Casbah',
        # デフォルト値をコマンドラインを使用した時の引数のヘルプに出してくれる
        # https://qiita.com/mimitaro/items/a845b45df35b39a59c95#argumentdefaultshelpformatter%E3%81%AE%E5%A0%B4%E5%90%88
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)

    parser.add_argument('dna',
                        metavar='dna',
                        help='dna text or dna text file')

    args = parser.parse_args()

    return Args(args.dna)


# --------------------------------------------------
def main() -> None:
    """ Make a jazz noise here """

    args = get_args()
    input_dna_info = args.dna

    dna_sequesnce: str

    # ファイル名の場合はファイルを開いて中を読み取る、そうでない場合は与えられた文字列ごと
    if '.' in input_dna_info:
        # TODO: 開けなかった時のエラーハンドリング考える
        with open(input_dna_info, "r") as file:
            dna_sequesnce = file.read()
    else:
        dna_sequesnce = input_dna_info

    # 入力した文字列が不適切な場合は閉じる
    # https://techplay.jp/column/463
    if re.match('[AGCT]', dna_sequesnce, flags=0) == 'None':
        print('DNAの塩基配列(A,G,C,T)に含まれない文字が含まれています')
        exit()

    a_count = dna_sequesnce.count('A')
    g_count = dna_sequesnce.count('G')
    c_count = dna_sequesnce.count('C')
    t_count = dna_sequesnce.count('T')

    print(a_count, g_count, c_count, t_count)
# --------------------------------------------------
if __name__ == '__main__':
    main()