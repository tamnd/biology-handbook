---
title: Đếm sếu mỗi mùa đông
source: content/F5-mathematical-models-in-biology/02-discrete-steps/01-cranes-counted-each-winter.md
source_hash: "dd77a0c5"
translator: agent:f5-ch02
reviewed_by: ""
---

Hãy nghĩ đến mùa đông năm 1996 ở Aransas. Số đếm là 160 con sếu. Mùa xuân chúng bay lên phía bắc và làm tổ, thường có hai trứng. Mùa thu đàn sếu trở về. Một số con vắng mặt. Bên cạnh vài cặp khác có một con non màu quế đi theo, nên bạn phân biệt được nó với những con trưởng thành màu trắng [@cwsfws2005].

Năm 1997 có 152 con trưởng thành và 30 con non. Cả 152 con đều đã ở trong đàn mùa đông trước. Vậy trong 160 con có 8 con vắng mặt. Bạn có thể làm sổ:

$$ 160 - 8 + 30 = 182. $$

Nói bằng lời: số chim của mùa đông sau là số chim của mùa đông này, bớt đi số đã mất, cộng thêm số con non.

Hãy tính tay thêm ba năm trước khi dùng chữ. Số chim bây giờ, bớt số mất đi, cộng số con non, cho ra cột cuối [@cwsfws2005].

| Mùa đông | Số chim bây giờ | Mất trước mùa đông sau | Con non ở mùa đông sau | Số chim ở mùa đông sau |
| --- | --- | --- | --- | --- |
| 1996 | 160 | 8 | 30 | 182 |
| 1997 | 182 | 17 | 18 | 183 |
| 1998 | 183 | 12 | 17 | 188 |
| 1999 | 188 | 17 | 9 | 180 |

Con số cuối của mỗi dòng là số đếm đầu của dòng dưới. Đó là ý tưởng của cả chương: cái đi ra khỏi bước này là cái đi vào bước sau.

## Từ sổ sách đến quy tắc

Bây giờ hãy dùng chữ. Gọi $t$ là số mùa đông tính từ mùa đông đầu tiên, nên 1996 là $t = 0$ và 1997 là $t = 1$. Gọi $N_t$ là số chim trong mùa đông $t$. Chữ $t$ nhỏ là một nhãn tên, không phải một thừa số. Theo cách nói của Chương 1, Mô hình dùng để làm gì, $N$ là [[state-variable|biến trạng thái]]: con số thay đổi mà bạn theo dõi.

Một đàn 160 con mất 8 con, và một đàn 80 con có lẽ sẽ mất 4. Vì thế nên tính trên mỗi con. Gọi $d$ là số mất đi tính trên mỗi con trong một bước, và $b$ là số con non tính trên mỗi con trong một bước. Khi đó số mất đi là $d N_t$, số con non là $b N_t$, và sổ sách ghi
$$ N_{t+1} = N_t - d N_t + b N_t. $$ {#eq:f5-02-books}

::: definition def:f5-02-difference-equation (Phương trình sai phân) {lean="none: a name for a kind of rule, with no statement to prove"}
**Phương trình sai phân** là một quy tắc cho biết trạng thái của một hệ sau một bước từ trạng thái của nó trước bước đó. Cùng với một giá trị đầu, nó cho cả dãy trạng thái.
:::

Cái tên đến từ hiệu $N_{t+1} - N_t$, tức sự thay đổi trong một bước. Quy tắc này còn được gọi là một ánh xạ, vì nó biến một số thành một số khác.

::: example ex:f5-02-one-crane-year (Sinh ra và mất đi tính trên mỗi con)
Từ 1996 đến 1997 đàn có $N = 160$ con, mất $8$ và thêm $30$. Số mất đi tính trên mỗi con là $d = 8/160 = 0.050$, và số con non tính trên mỗi con là $b = 30/160 = 0.188$ (đã làm tròn). Đặt chúng trở lại vào @eq:f5-02-books:
$$ 160 - 0.050 \times 160 + 0.1875 \times 160 = 160 - 8 + 30 = 182. $$
Các số $b$ và $d$ không có đơn vị, vì chúng là số chim trên số chim. Nhưng chúng gắn với một bước dài một năm.
:::

Các số $b$ và $d$ là tham số của quy tắc: những con số mà quy tắc giữ cố định trong khi trạng thái thay đổi ([[model-parameter|tham số của mô hình]]). Nhưng trong bốn năm của bảng, số mất đi tính trên mỗi con là 0,050, 0,093, 0,066 và 0,090. Khi mục sau giữ chúng cố định, đó là một giả định.

## Bước thời gian che đi điều gì

Một bước là một năm, vì người ta đếm mỗi năm một lần. Sổ sách không nói một con chim chết vào lúc nào trong năm. Chúng cũng che đi tuổi. Một con sếu làm tổ lần đầu sớm nhất là lúc ba tuổi [@cwsfws2005], nhưng trong @eq:f5-02-books con nào cũng được tính như nhau. Một đàn 100 chim non và một đàn 100 chim già sẽ nhận cùng một dự báo. Muốn có các nhóm tuổi thì cần nhiều biến trạng thái, và @sec:beetles-in-a-jar có ba biến.

Quy tắc theo bước hợp nhất khi chính sự sống đi theo bước. Nhiều côn trùng ở vùng khí hậu ôn hoà có một thế hệ mỗi năm: con trưởng thành đã chết khi lứa con lớn lên [@may1976]. Một con sếu sống nhiều năm, và ở đây bước thời gian đến từ việc đếm. Với những thứ thay đổi ở mọi lúc, Chương 3, Tốc độ thay đổi, thu nhỏ bước dần dần cho đến khi nó biến mất.

::: check chk:f5-02-next-year
Mùa đông năm 2000 đàn có 180 con. Trước mùa đông sau, 19 con đã mất và 15 con non đến. Hãy tìm số đếm tiếp theo, và tìm $b$ và $d$ của bước này.
:::

::: check chk:f5-02-name-the-parts
Trong @eq:f5-02-books, những chữ nào là tham số và chữ nào là biến trạng thái? Chữ nhỏ $t+1$ nghĩa là gì?
:::
