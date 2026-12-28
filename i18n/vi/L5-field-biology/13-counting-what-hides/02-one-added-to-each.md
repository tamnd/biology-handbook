---
title: Mỗi số thêm một
source: content/L5-field-biology/13-counting-what-hides/02-one-added-to-each.md
source_hash: "d5a25da7"
translator: agent:l5-ch13
reviewed_by: ""
---

Trời đang mưa, và An đã làm cái ao nhỏ nhất thế giới: một cái cốc có bốn hạt đậu, hai hạt có vạch bút chì. An nhắm cả hai mắt và lấy ra hai hạt. Cả hai đều không có vạch. Quy tắc của mục trước nói $2 \times 2 / 0$, và không có con số nào như thế.

Một bàn tay có thể lấy đúng hai hạt trơn, nên quy tắc cần được sửa.

## Mọi nắm tay của một cái cốc nhỏ

Gọi các hạt có dấu là A và B, các hạt trơn là c và d. Có sáu nắm tay có thể xảy ra: AB, Ac, Ad, Bc, Bd, cd. Nếu bàn tay không để ý, nắm nào cũng xảy ra thường xuyên như nhau. Một trong sáu nắm không có hạt nào có dấu, bốn nắm có một hạt, và một nắm có hai hạt.

Douglas Chapman công bố một cách sửa vào năm 1951 [@chapman1951]. Cộng một vào mỗi số trong ba số đếm, tính như trước, và cuối cùng bớt đi một.

$$ \hat N = \frac{(M+1)(C+1)}{R+1} - 1 $$

Mẫu số không bao giờ bằng không. Với cái cốc, $M$ và $C$ đều bằng 2, nên tử số là $3 \times 3 = 9$.

::: example ex:l5-13-cup-of-four (Sáu nắm tay, một trung bình)
*Không hạt nào có dấu*, một nắm: $9 / 1 - 1 = 8$. *Một hạt có dấu*, bốn nắm: $9 / 2 - 1 = 3.5$. *Hai hạt có dấu*, một nắm: $9 / 3 - 1 = 2$.

*Trung bình của cả sáu nắm:*
$$ \frac{8 + 4 \times 3.5 + 2}{6} = 4 $$
:::

Trong cốc có bốn hạt đậu, và trung bình là bốn. Không một nắm riêng nào cho ra bốn. Quy tắc trật về cả hai phía, và tính trên mọi nắm thì các lần trật bù cho nhau. Một quy tắc có thói quen này được gọi là *không chệch*. Điều đó không nói rằng câu trả lời của bạn hôm nay là đúng.

## Nó cũng đúng với những cái lọ lớn hơn

::: proposition prop:l5-13-chapman-unbiased (Ước lượng Chapman không kéo về một phía)
Một nơi đóng kín có $N$ con vật, và $M$ con trong đó có dấu. Lần bắt thứ hai lấy $C$ con, và $R$ con trong đó mang dấu. Mọi con vật có khả năng vào lần bắt thứ hai như nhau, nên mọi nhóm $C$ con đều có cùng một cơ hội. Cho $M + C$ ít nhất bằng $N$. Khi đó trung bình của
$$ \frac{(M+1)(C+1)}{R+1} - 1 $$
trên mọi lần bắt thứ hai có thể xảy ra bằng đúng $N$.
:::

*Đóng kín* nghĩa là giữa hai lần bắt không con nào đến, đi, sinh ra hay chết, và không dấu nào bị mất.

Chứng minh cần một kí hiệu: $\binom{n}{k}$ là số cách chọn $k$ vật từ $n$ vật. Với cái cốc, $\binom{4}{2} = 6$. Khi $k$ lớn hơn $n$ thì không có cách nào, và con số này bằng 0.

::: proof
Ta nói về hạt cườm: $M$ hạt đỏ, $N - M$ hạt trắng, và một nắm $C$ hạt.

*Bước 1. Đếm các nắm tay.* Có $\binom{N}{C}$ nắm, nắm nào cũng có cùng một cơ hội. Để có một nắm với $r$ hạt đỏ, hãy chọn $r$ trong $M$ hạt đỏ và $C - r$ trong các hạt trắng. Như thế có $\binom{M}{r}\binom{N-M}{C-r}$ nắm.

*Bước 2. Nói rõ cần chứng tỏ điều gì.* Ta chứng tỏ rằng trung bình của $(M+1)(C+1)/(R+1)$ là $N + 1$. Để tìm nó, hãy cộng giá trị này trên mọi nắm rồi chia cho số nắm.

*Bước 3. Một phép đổi chỗ.* Một câu lạc bộ có $M + 1$ người cử một đội $r + 1$ người, có đội trưởng. Chọn đội trưởng trước rồi chọn $r$ người khác: có $(M+1)\binom{M}{r}$ cách. Hoặc chọn đội trước rồi chọn đội trưởng: có $(r+1)\binom{M+1}{r+1}$ cách. Cả hai đếm cùng những đội ấy, nên hai số bằng nhau. Chia cho $r + 1$:
$$ \frac{M+1}{r+1}\binom{M}{r} = \binom{M+1}{r+1} $$

*Bước 4. Một cái lọ thứ hai.* Cộng $(M+1)/(R+1)$ trên mọi nắm. Theo Bước 1 và Bước 3, các nắm có $r$ hạt đỏ cho $\binom{M+1}{r+1}\binom{N-M}{C-r}$. Hãy đọc số này như một phép đếm ở một cái lọ khác. Lọ ấy có thêm một hạt đỏ, tức là $N + 1$ hạt tất cả, và từ đó ta lấy những nắm lớn hơn, $C + 1$ hạt. Tích trên đếm các nắm lớn có $r + 1$ hạt đỏ. Cho $r$ chạy qua 0, 1, 2 và cứ thế. Tổng đếm mọi nắm lớn có ít nhất một hạt đỏ.

*Bước 5. Điều kiện bước vào ở đây.* Ta có bỏ sót những nắm lớn không có hạt đỏ nào không? Một nắm như thế cần $C + 1$ hạt trắng. Có $N - M$ hạt trắng, và vì $M + C$ ít nhất bằng $N$ nên số này nhiều nhất là $C$. Vậy không có nắm nào như thế. Tổng đếm mọi nắm lớn, và có $\binom{N+1}{C+1}$ nắm.

*Bước 6. Lại phép đổi chỗ ấy.* Ta còn thừa số $C + 1$. Theo Bước 3, với $N$ và $C$ thay cho $M$ và $r$, $(C+1)\binom{N+1}{C+1} = (N+1)\binom{N}{C}$. Chia cho số nắm, $\binom{N}{C}$, và trung bình là $N + 1$.

*Bước 7. Bớt đi một.* Trung bình của ước lượng là $N + 1 - 1 = N$.
:::

Hãy đọc Bước 4 hai lần. Những số một mà ta cộng vào là thêm một hạt đỏ và thêm một chỗ trong tay.

## Khi điều kiện không đúng

Đánh dấu 50 trên 200 con cá và bắt 50 con. Tổng là 100, kém xa 200. Bây giờ tổng ở Bước 5 thiếu một số nắm lớn, nên trung bình ra quá nhỏ. Nhỏ bao nhiêu? Chúng tôi đã tính chính xác từ Bước 1. Với 5 hạt đậu, 2 hạt có dấu và nắm 2 hạt, trung bình là 4,70. Với 200 con cá và 25 cùng 25, nó là 195,8. Với 50 và 50, sức kéo nhỏ đến mức không thấy được, vì gần như không bao giờ có nắm nào thiếu hẳn dấu. Một giáo trình đòi ít nhất bảy con có dấu trong lần bắt thứ hai [@krebs2021].

::: example ex:l5-13-chapman-jar (Lại cái lọ 40 và 50)
$$ \hat N = \frac{41 \times 51}{11} - 1 = 189.1 $$

Quy tắc đơn giản đã cho 200.
:::

*Mười phút với bốn mẩu giấy.* Viết A, B, c và d lên các mẩu giấy rồi gấp lại. Rút hai mẩu, đếm chữ hoa, bỏ lại và lắc. Làm như thế 30 lần. Mỗi lần rút, viết 8, 3,5 hoặc 2 rồi lấy trung bình. Nó gần 4 đến đâu?

Bạn chỉ có một lần bắt thứ hai. Lần ấy có thể trật bao xa?
