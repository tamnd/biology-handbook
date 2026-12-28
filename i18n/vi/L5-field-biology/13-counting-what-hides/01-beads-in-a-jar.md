---
title: Hạt cườm trong lọ
source: content/L5-field-biology/13-counting-what-hides/01-beads-in-a-jar.md
source_hash: "5ed16644"
translator: agent:l5-ch13
reviewed_by: ""
---

Một trang sổ tay, với số liệu tự đặt: "Vườn 1, ngày 14 tháng 5 năm 2026, 06:40. THẤY: sáu con ốc sên trên tường. Chấm một chấm sơn trắng lên mỗi vỏ. Ngày 15 tháng 5, 06:30. THẤY: tám con ốc sên, hai con có chấm. ĐOÁN: số ốc sên nhiều hơn hẳn tám con."

Bạn có thể nói gì hơn là "nhiều hơn hẳn" không? Một lọ hạt cườm cho thấy cách làm.

## Tỉ lệ màu đỏ

Hãy lấy một cái lọ có những hạt cườm trắng chưa ai đếm, và làm bốn việc của @fig:l5-13-bead-strip.

::: mechanism mech:l5-13-share (Hai nắm tay cho ra một con số như thế nào)
1. *Lấy nắm thứ nhất và đếm.* Nó có 12 hạt. Tô chúng màu đỏ.
2. *Bỏ lại và trộn.* Bây giờ trong lọ có 12 hạt đỏ giữa các hạt trắng.
3. *Lấy nắm thứ hai mà không nhìn.* Nó có 10 hạt, và ba hạt trong đó màu đỏ.
4. *So sánh các tỉ lệ.* Trong tay, 3 trên 10 hạt màu đỏ. Nếu nắm tay là một mẫu công bằng, thì khoảng 3 trên 10 hạt trong lọ cũng màu đỏ. Bạn biết có 12 hạt đỏ, và 12 là ba phần mười của 40. Vậy trong lọ có khoảng 40 hạt.

::: figure fig:l5-13-bead-strip {fig=l5-13-bead-strip width=1 alt="Bốn khung. Khung 1, nắm thứ nhất: một cái lọ có hạt cườm trắng, và mười hai hạt đỏ bên cạnh. Khung 2, trộn: cái lọ có bốn mươi hạt, mười hai hạt màu đỏ. Khung 3, nắm thứ hai: mười hạt, ba đỏ và bảy trắng. Khung 4, so sánh: một thanh ngắn có ba trên mười phần màu đỏ ở trên một thanh dài có 12 trên 40 phần màu đỏ."}
Bốn bước từ hai nắm tay đến một con số. Tỉ lệ màu đỏ trong tay thay cho tỉ lệ trong lọ. Số liệu tự đặt.
:::
:::

Toàn bộ ý tưởng là như thế. Bạn biết số hạt đỏ, vì chính bạn đã bỏ chúng vào. Nắm thứ hai cho bạn biết chúng là phần nào của cái lọ.

Với ốc sên, hai trên tám là một phần tư. Sáu con có chấm sơn là khoảng một phần tư của tất cả, vậy có khoảng 24 con.

::: definition def:l5-13-mark-recapture (Đánh dấu và bắt lại) {lean="none: a definition in words; no formal statement is made"}
**Đánh dấu và bắt lại** là một cách ước lượng có bao nhiêu con vật sống ở một nơi. Bạn bắt một số con, đánh dấu rồi thả chúng ra. Khi chúng đã trộn lẫn với những con khác, bạn bắt lần thứ hai. Tỉ lệ con có dấu trong lần bắt ấy thay cho tỉ lệ của chúng ở cả nơi đó.
:::

*Dấu* là bất kì dấu hiệu nào giúp bạn nhận lại một con vật: một chấm trên con ốc sên, một cái vòng ở chân chim, hay một đốm mà con vật có từ khi sinh ra. *Con bắt lại* là con vật có dấu trong một lần bắt sau.

## Từ lời sang chữ cái

Hãy cho mỗi số đếm một chữ cái.

| Chữ cái | Nó đếm cái gì | Trong dải hình |
| --- | --- | --- |
| $N$ | mọi con vật ở nơi đó; không ai biết con số này | ? |
| $M$ | các con được đánh dấu trong lần bắt thứ nhất | 12 |
| $C$ | các con trong lần bắt thứ hai | 10 |
| $R$ | các con có dấu trong lần bắt thứ hai | 3 |

Tỉ lệ ở nơi đó là $M/N$, và tỉ lệ trong tay là $R/C$. Đặt hai tỉ lệ bằng nhau rồi giải. Cái mũ trên $\hat N$ nói "đây là ước lượng của $N$".

$$ \frac{M}{\hat N} = \frac{R}{C} \quad\Longrightarrow\quad \hat N = \frac{M C}{R} $$

Người ta gọi đây là [ước lượng Lincoln-Petersen]{.idx}.

::: example ex:l5-13-forty-and-fifty (Cái lọ trong dự đoán của bạn)
$$ \hat N = \frac{40 \times 50}{10} = 200 $$

Một phần năm nắm tay màu đỏ, và 40 là một phần năm của 200. Nếu chỉ có 5 hạt đỏ thì ước lượng là 400. Ít con có dấu trong lần bắt thứ hai nghĩa là nhiều con vật ở nơi đó.
:::

Đó là câu trả lời cho dự đoán thứ nhất. Bước từ nắm tay sang cái lọ cần một điều hơn hết: bàn tay không được để ý đến màu. Mỗi *con vật* phải có cùng một cơ hội vào lần bắt thứ hai, có dấu hay không, giống như các ô của cánh đồng ở Chương 12, Một mẫu công bằng. Tập F4 gọi đó là [[random-sample>|mẫu ngẫu nhiên]]. Bạn lắc được một cái lọ. Bạn không lắc được một cái ao.

## Mười phút bên bàn

Lấy một cốc đậu khô, và đừng đếm. Lấy ra 20 hạt, kẻ một vạch bút chì lên mỗi hạt, bỏ lại và lắc. Không nhìn, lấy ra 25 hạt. Tính ước lượng. Rồi đổ cốc ra và đếm. Hai con số cách nhau bao xa? Căn bếp nào cũng được, trong thành phố, bên ruộng lúa hay ở một thị trấn nhiều vườn.

::: check chk:l5-13-which-number
Một nhóm chấm sơn lên 80 con bọ cánh cứng. Hai ngày sau họ bắt 60 con, và 16 con trong đó có chấm. Số nào là $M$, số nào là $C$ và số nào là $R$? Ước lượng là bao nhiêu?
:::

Bạn viết gì khi nắm thứ hai không có hạt đỏ nào? Khi đó quy tắc bảo bạn chia cho số không.
