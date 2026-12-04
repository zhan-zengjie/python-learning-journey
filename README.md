# Python 学习记录

2026 年 10 月开始系统学 Python。这个仓库是从零开始的每日代码、练习题，以及我给自己出的题。

不是作品集——作品在另一个仓库：[excel-cleaner](https://github.com/zhan-zengjie/excel-cleaner)。

---

## 目录结构

| 路径 | 内容 |
|---|---|
| `python-basics/` | 跟黑马程序员教程写的代码，按 `dayNN` 编号 |
| `python-practice/` | 练习题（分三块，见下） |
| `PROJECT_LOG.md` | 作品记录，区分"练习 / 实验 / 项目" |

`python-practice/` 下面：

| 路径 | 内容 |
|---|---|
| `practiceNN.py` | 基础题练习 |
| `independent-practice/ownNN.py` | 自己给自己出的题 |
| `freecodecamp/` | freeCodeCamp 上的题目 |

---

## 命名规则

看懂名字就知道是什么，不用点进去：

| 文件名 | 含义 |
|---|---|
| `dayNN.py` | 第 NN 天的跟课代码，数字越大越靠后 |
| `dayNN.sql` | 数据库部分的那几天 |
| `practiceNN.py` | 第 NN 道练习题 |
| `ownNN.py` | 自己出的第 NN 道题 |

新增内容沿用同一套编号往后加就行。

---

## 怎么看

从 `day01` 往后按顺序翻，就是一条从基础语法到数据库、并发、网络的学习路径。

`independent-practice/` 里那几道是我自己设计的题目，不是抄答案的练习——如果只想看一样东西，看这里。

---

## 说明

- 这是练习代码，不是给人用的工具。有些路径写死在本机，换台电脑直接跑不一定能过。
- 数据库相关的那几天需要本地 MySQL 和 `python-basics/config.py` 里的配置。
- 代码用 Git 管理，每完成一次练习提交一次。
