---
title: Tóm tắt
source: content/F4-experiments-and-statistics/11-two-groups/summary.md
source_hash: d2ac79fd
translator: agent:f4-ch11
reviewed_by: ""
---

- Một khoảng cách giữa hai trung bình nhóm không thể đọc tự nó, vì hai nhóm rút từ cùng một nguồn luôn khác nhau một chút do may rủi. Bạn cân khoảng cách, tín hiệu, với độ trải bên trong các nhóm, nhiễu: cùng một khoảng cách là bằng chứng mạnh khi các nhóm chặt và không là bằng chứng gì khi chúng trải rộng (@sec:signal-over-noise, @def:f4-11-t-test).
- Thống kê t là tín hiệu trên nhiễu: hiệu của hai trung bình chia cho sai số chuẩn của hiệu đó, cái cộng phương sai của mỗi trung bình, $s_1^2 / n_1$ và $s_2^2 / n_2$, rồi lấy căn (@def:f4-11-t-statistic). Nó là một con số thuần túy đếm xem bạn có bao nhiêu bề rộng nhiễu của khoảng cách, và dạng Welch giữ hai độ trải tách rời nên các nhóm không cần trải theo cùng một kiểu.
- Bạn đọc t trên nền phân phối t, cái rộng hơn ở đuôi so với chuông chuẩn vì độ trải ở phần dưới của t được ước lượng từ chính cái mẫu nhỏ và có thể ra quá nhỏ (@sec:the-t-distribution). Bề rộng do bậc tự do định đoạt, lượng dữ liệu đứng sau ước lượng độ trải; khi chúng lớn lên đường cong t dâng lên gặp chuẩn (@def:f4-11-degrees-of-freedom).
- Làm bằng tay, một phép so sánh hai nhóm chạy: khoảng cách, rồi nhiễu từ hai độ trải và cỡ, rồi t, rồi một lần đọc trên đường cong cho một giá trị p, và một khoảng tin cậy cho khoảng cách dưới dạng một dải thay vì một phán quyết (@sec:a-worked-comparison). Phép kiểm định t và phép kiểm định hoán vị của Chương 9 trả lời cùng câu hỏi và nhất trí trên dữ liệu dạng chuông.
- Khi các đơn vị được khớp theo từng đơn vị, phép kiểm định t ghép cặp lấy hiệu bên trong mỗi cặp, biến hai nhóm thành một mẫu các hiệu và kiểm định xem trung bình của chúng có xa không (@def:f4-11-paired-t-test). Ghép cặp triệt tiêu nhiễu loạn mà cặp chia chung, nên nó có thể thấy một hiệu ứng mà phép kiểm định hai nhóm để lại bị chôn trong nhiễu (@sec:pairing).

@fig:f4-11-summary đặt chương lên một bức tranh.

::: figure fig:f4-11-summary {fig=f4-11-summary width=0.9 alt="Một bức tranh đơn về phép kiểm định t. Ở góc trên bên trái một phân số lớn: phần trên mang nhãn tín hiệu, khoảng cách giữa hai trung bình, vẽ thành hai vạch ngắn cách nhau một quãng; phần dưới mang nhãn nhiễu, độ trải bên trong các nhóm, vẽ thành một dải; và một dấu bằng dẫn tới một con số thuần túy t. Bên phải phân số một đường cong t nhỏ với đuôi dày hơn được đánh dấu, chỗ bạn đọc t trên đó. Dọc theo đáy một dải cho thấy ý ghép cặp: hai cột nối từng cặp một gộp lại thành một cột hiệu chặt nằm trên một vạch không. Một băng ngang viết khoảng cách trên độ trải, đọc trên nền đường cong t."}
Chương trong một bức tranh. Thống kê t là khoảng cách trên độ trải, một con số thuần túy đọc trên nền đường cong t, mà đuôi dày hơn với một mẫu nhỏ. Khi các đơn vị được ghép cặp, hai cột trải rộng gộp lại thành một cột hiệu trong cặp chặt, và phép kiểm định đọc xem cột đó có nằm trên không hay không.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| thống kê t | @sec:building-the-t |
| phép kiểm định t ghép cặp | @sec:pairing |

Chương cũng xem lại phép kiểm định t, gặp lần đầu ở quyển nhà trường S25, và bậc tự do, gặp lần đầu ở Quyển G1.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $t$ | thống kê t, khoảng cách giữa hai trung bình trên sai số chuẩn của khoảng cách | @sec:building-the-t |
| $d$ | hiệu bên trong một cặp được khớp | @sec:pairing |
| $\bar{d}$ | trung bình của các hiệu ghép cặp | @sec:pairing |

Chương dùng lại ba kí hiệu từ phần trước của tập sách: trung bình mẫu $\bar{x}$, độ lệch chuẩn mẫu $s$ và cỡ mẫu $n$.

## Nhớ lại

Gấp sách lại và trả lời ra giấy. Câu cuối đi về phía trước trong tập sách này.

::: check chk:f4-11-recall
1. Vì sao một khoảng cách giữa hai trung bình nhóm không thể đọc tự nó, và bạn cân nó với cái gì?
2. Viết thống kê t cho hai nhóm bằng lời, gọi tên tín hiệu và nhiễu, và nói vì sao t không mang đơn vị.
3. Vì sao phân phối t rộng hơn ở đuôi so với chuông chuẩn với một mẫu nhỏ?
4. Bậc tự do đếm cái gì, và điều gì xảy ra với đường cong t khi chúng lớn lên?
5. Phép kiểm định t ghép cặp làm gì với hai nhóm, và vì sao ghép cặp thấy được một hiệu ứng mà phép kiểm định hai nhóm bỏ sót?
6. Khi nào bạn với tới phép kiểm định hoán vị của Chương 9 thay vì phép kiểm định t? (Chương này, nhìn lại Chương 9.)
:::
