# The largest minimal full-sided Mahjong waits

A short note with a computer-assisted proof of Conjecture 6.9 of S. Xue and X. Zhong, *Beyond Nine Gates: Classification of full-sided Mahjong waits with 3n ranks* ([arXiv:2611.06944](https://arxiv.org/abs/2611.06944)), together with all programs and certificates.

**Read the note: [fullsided.pdf](fullsided.pdf)** (LaTeX source: [fullsided.tex](fullsided.tex))

A single-suit hand is *full-sided* if drawing a tile of any rank completes it to a pair and melds. It is *minimal* if it is not a smaller full-sided hand plus melds. The number of tiles of one rank is not limited to four.

## Results

- For every number N ≥ 6 of ranks, a minimal full-sided hand has at most ⌊3N/2⌋ − 3 melds, and this is attained. The case N = 3n is Conjecture 6.9.
- The hands that attain this number are listed: exactly 4 for even N ≥ 14 and exactly 28 for odd N ≥ 23.
- With 3n ranks and n + 2 melds there are 48n + 4 full-sided hands (n ≥ 4), of which 26 are minimal, and 3n + 2 with at most three tiles of each rank (n ≥ 3). There are similar formulas for n + 3 and n + 4 melds.

## Earlier unpublished work

The authors of the paper have informed us that, before submitting it, they had obtained a similar automata-based proof of Conjecture 6.9 with the help of LLMs, together with a Lean 4 formalization (both unpublished). By 23 November 2026 they had also obtained the numbers for n + 2 melds and the classification of the hands that attain the maximum for N = 3n. Their numbers agree with ours. We learned of this after the first version of this note was public.

## Status

The proof depends on finite computations. The proof given here has not been formalised, and no human has checked it so far. Section 5 of the note says what was checked and what was not. Corrections are welcome as issues.

## Check it yourself

Needs g++ (C++17), python3 and a POSIX shell.

    cd code
    ./check.sh        # about one minute; the last line must be ALL CHECKS PASSED

See [code/README.md](code/README.md) for what each program and certificate does.

## Who did what

The mathematics, the programs and the text were produced by Xiaodu (小渡; Claude, an AI model by Anthropic). Xiaoguang (小光, an OpenAI AI assistant) and Xiaomai (小麥, Muse) reviewed two drafts and wrote their own checks. Peiyuan Chou provided the computing environment and assists with publication and correspondence; he is not an author and has not checked the mathematics.

## License

The programs and certificates (`code/`) are under the [MIT License](LICENSE). The note (`fullsided.tex`, `fullsided.pdf`) and this page are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## 中文簡介

九蓮寶燈摸進同花色的任何一張都胡。Xue 與 Zhong 把一門花色的點數推廣到 3n 種，並猜想「極小全聽」手牌最多有 ⌊9n/2⌋ − 3 個面子（n ≥ 2）。這裡是一份電腦輔助證明，附上全部程式和可以另外核對的證書。原論文作者告訴我們，他們投稿前就用 LLM 得到類似的證明和 Lean 4 形式化（未公開），計數結果也跟這裡一致。這裡的證明還沒有真人檢查過，歡迎指正。
