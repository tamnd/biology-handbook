---
title: Một năm đông đúc
source: content/F5-mathematical-models-in-biology/02-discrete-steps/03-a-year-with-a-crowd.md
source_hash: "c1208cf6"
translator: agent:f5-ch02
reviewed_by: ""
---

Một cặp sếu Mỹ trên đầm lầy mùa đông không chia sẻ chỗ của mình. Chúng giữ một lãnh thổ và đuổi những con sếu khác ra. Trong một nghiên cứu ở thập niên 1980, lãnh thổ ấy rộng trung bình 117 hecta, và các lãnh thổ nhỏ dần khi đàn lớn lên [@cwsfws2005]. Đầm lầy thì không lớn lên. Đến một số sếu nào đó, cặp tiếp theo không tìm được chỗ.

Bãi cỏ là một trường hợp dễ hơn. Hãy nghĩ đến một loài cây sống một năm: nó mọc lên từ hạt, nở hoa, rụng hạt rồi chết. Bãi cỏ này và các con số của nó là bịa ra. Khi các cây đứng xa nhau, trung bình mỗi cây để lại 1,5 cây cho năm sau. Khi có 1 000 cây ở đó, ánh sáng và nước chỉ đủ để mỗi cây được thay bằng đúng một cây.

## Thêm một cây bên cạnh thì mất gì

Hãy nhìn mức tăng trên mỗi cây: sự thay đổi trong một bước, chia cho số cây. Trên bãi cỏ trống nó là $\lambda - 1$, ở đây là $0.5$. Ở 1 000 cây nó là 0. Giả định là một đường thẳng nối hai điểm đó: mỗi cây thêm vào hạ mức tăng trên mỗi cây xuống cùng một lượng. Phần (a) của @fig:f5-02-crowding cho thấy điều này.

Bây giờ hãy điền một bảng. Phần chỗ còn trống là $1 - N/1000$. Số cây mới là $0.5$ nhân với số cây nhân với phần chỗ trống.

| Năm | Số cây bây giờ | Phần chỗ còn trống | Số cây thêm | Số cây năm sau | Khi không đông đúc |
| --- | --- | --- | --- | --- | --- |
| 0 | 100 | 0,900 | 45 | 145 | 150 |
| 1 | 145 | 0,855 | 62 | 207 | 225 |
| 2 | 207 | 0,793 | 82 | 289 | 338 |
| 3 | 289 | 0,711 | 103 | 392 | 506 |

Ở dòng thứ hai có 145 cây, nên phần chỗ trống là $1 - 0.145 = 0.855$. Số cây thêm là $0.5 \times 145 \times 0.855 = 62$. Năm sau có $145 + 62 = 207$ cây. Cột cuối là quy tắc của @sec:the-same-factor-each-year với $\lambda = 1.5$. Sau bốn bước, sự đông đúc đã lấy đi hơn một trăm cây.

Viết bằng chữ, $K$ là số cây mà ở đó sự đông đúc làm ngừng tăng trưởng. Số cây thêm là $(\lambda - 1) N_t (1 - N_t/K)$, và quy tắc là

$$ N_{t+1} = N_t + (\lambda - 1)\, N_t \left(1 - \frac{N_t}{K}\right). $$ {#eq:f5-02-crowding}

::: figure fig:f5-02-crowding {fig=f5-02-crowding width=1 alt="Phần a: đường thẳng của mức tăng trên mỗi cây theo số cây đi xuống từ 0,5 khi không có cây, qua số không ở 1 000 cây, đánh dấu K. Phần b: số cây năm sau theo số cây năm nay. Một đường cong bắt đầu từ số không, chạy phía trên một đường chéo đứt nét mảnh và gặp nó ở 1 000."}
Sự đông đúc với $\lambda = 1.5$ và $K = 1000$. (a) Giả định: mức tăng trên mỗi cây giảm theo đường thẳng. (b) Quy tắc suy ra từ đó. Nơi đường cong nằm trên đường chéo đứt nét, năm sau có nhiều cây hơn.
:::

::: model mod:f5-02-crowding (Một năm đông đúc) {lean="none: a set of assumptions about a population, with no statement to prove"}
*Giả định.* Mỗi bước một thế hệ. Mọi cây đều giống nhau, và mọi năm cũng vậy. Không có hạt nào vào hay ra. Mức tăng trên mỗi cây giảm theo đường thẳng, từ $\lambda - 1$ trên bãi cỏ trống đến 0 ở $K$.

*Quy tắc.* Số cây năm sau theo @eq:f5-02-crowding.

*Mô hình hỏng ở đâu.* Đường thẳng xuống dưới $-1$ khi $N$ lớn, và khi đó quy tắc cho một số nhỏ hơn không. Điều này xảy ra khi vượt $\lambda K / (\lambda - 1)$. Với bãi cỏ này, đó là 3 000 cây.
:::

## Quy tắc nói gì

- **Ít cây.** Nếu $N$ nhỏ so với $K$ thì $N/K$ gần 0 và phần trong ngoặc gần 1. Quy tắc trở thành $N_{t+1} = N_t + (\lambda - 1) N_t = \lambda N_t$, tức quy tắc cũ.
- **Bãi cỏ đầy.** Nếu $N = K$, phần trong ngoặc là 0, không có gì được thêm vào, và năm sau lại có $K$ cây.
- **Quá nhiều cây.** Nếu $N$ lớn hơn $K$, phần trong ngoặc nhỏ hơn 0, và năm sau có ít cây hơn.

Sinh thái học gọi $K$ là [[carrying-capacity>|sức chứa của môi trường]]. Trong quy tắc này, đó là số cây mà ở đó cây con thay thế vừa đúng cây chết. Nó đến từ sinh ra và chết đi trong điều kiện của một nơi, và nó dịch chuyển khi điều kiện dịch chuyển.

Đường thẳng chỉ là cách ngắn nhất để nói "đông đúc thì tăng chậm lại". Một dạng khác mang tên nhà khoa học nghề cá William Ricker [@ricker1954]. Ở đó mỗi con vật thêm vào nhân sự tăng trưởng với cùng một hệ số nhỏ hơn 1:

$$ N_{t+1} = N_t\, \lambda^{1 - N_t/K}. $$ {#eq:f5-02-ricker}

Khi ít cây, quy tắc lại là $\lambda N_t$, và ở $K$ con số giữ nguyên. Nó không bao giờ xuống dưới không. Từ 100 cây với $\lambda = 1.5$ nó cho 144, 204, 282 và 377, hơi chậm hơn 145, 207, 289 và 392 của bảng. Hai câu chuyện khác nhau có thể cho gần như cùng một dãy số.

::: check chk:f5-02-next-crowded-year
Hãy viết tiếp bảng thêm một dòng: bắt đầu từ 392 cây ở năm 4. Cho phần chỗ trống, số cây thêm và số cây của năm 5.
:::

::: check chk:f5-02-read-the-diagonal
Trong phần (b) của @fig:f5-02-crowding, một điểm trên đường chéo đứt nét có nghĩa gì? Số cây sẽ ra sao ở nơi đường cong chạy dưới đường chéo?
:::
