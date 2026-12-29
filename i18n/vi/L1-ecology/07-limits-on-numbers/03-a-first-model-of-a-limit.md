---
title: Mô hình đầu tiên về giới hạn
source: content/L1-ecology/07-limits-on-numbers/03-a-first-model-of-a-limit.md
source_hash: "f4f0863b"
translator: agent:l1-ch07
reviewed_by: ""
---

Năm con ốc bò trên thành một cái ao nhỏ. Đá trong ao xanh rêu tảo, và chưa có con ốc nào khác tìm ra nó. Số ốc sẽ thay đổi ra sao? Ta đếm số sinh, đếm số chết, và hỏi mỗi số phụ thuộc vào mức đông như thế nào. Các con số trong phần này được đặt ra cho tròn, để bạn theo được bằng một cây bút chì.

Giả sử trung bình một con ốc có 1,5 con mỗi năm, dù đông hay không. Trong một cái ao gần như trống, khả năng chết cho 0,5 lượt chết trên mỗi con ốc và mỗi năm. Mỗi con ốc trong ao cộng thêm 0,01 vào con số này, vì thức ăn ít đi. Hãy viết số sinh và số chết trên mỗi con ốc cho những cái ao có mức đông khác nhau.

| Số ốc trong ao | Số sinh trên mỗi con và mỗi năm | Số chết trên mỗi con và mỗi năm | Mức tăng trên mỗi con và mỗi năm | Mức tăng của cả ao, số ốc mỗi năm |
| --- | --- | --- | --- | --- |
| 5 | 1,5 | 0,55 | 0,95 | 4,75 |
| 25 | 1,5 | 0,75 | 0,75 | 18,75 |
| 50 | 1,5 | 1,00 | 0,50 | 25 |
| 75 | 1,5 | 1,25 | 0,25 | 18,75 |
| 100 | 1,5 | 1,50 | 0 | 0 |
| 120 | 1,5 | 1,70 | $-0.20$ | $-24$ |

Hãy tự điền hai cột cuối. Cột thứ tư là số sinh trừ số chết. Cột thứ năm là cột thứ tư nhân với số ốc.

Mức tăng trên mỗi con giảm từng bước đều nhau. Nhưng mức tăng của cả ao thì lên trước rồi mới xuống. Với 5 con ốc, con nào cũng sống tốt, nhưng chỉ có năm con. Với 100 con, mỗi con chỉ đủ thay thế chính nó. Ở mức 50 con, ao tăng nhiều nhất, và đó là câu trả lời cho câu tiên đoán thứ hai.

## Từ bảng đến công thức

Bây giờ viết lại điều đó bằng chữ. Gọi $N$ là số ốc và $t$ là thời gian tính bằng năm. Mỗi con ốc có $b$ con trong một năm, ở đây là 1,5. Trong ao trống, mỗi con ốc có mức tử vong $d$, ở đây là 0,5. Hiệu $r = b - d$ là tốc độ tăng trưởng trên mỗi cá thể trong ao trống, ở đây là 1 mỗi năm. Khi có nhiều ốc hơn, mức tăng trên mỗi con giảm theo một đường thẳng và bằng 0 tại số $K$, ở đây là 100. Đường thẳng bắt đầu ở $r$ và bằng 0 tại $K$ là $r(1 - N/K)$. Hãy kiểm tra bằng bảng: với $N = 25$ nó cho $1 \times (1 - 0.25) = 0.75$.

Mức tăng của cả ao là mức tăng trên mỗi con nhân với số con. Các nhà sinh học viết nó là $\frac{dN}{dt}$: số ốc mà ao có thêm trong một năm, tính theo tốc độ ở đúng lúc này.

::: model mod:l1-07-logistic (Tăng trưởng có giới hạn) {lean="none: a model of births and deaths in a pond, whose assumptions are about animals and not about numbers"}
*Giả thiết.* Không con ốc nào vào ao và không con nào ra. Mọi con ốc đều như nhau. Mức tăng trên mỗi con giảm theo một đường thẳng khi số ốc tăng, và nó phản ứng với mức đông của đúng lúc này, không chậm trễ. Các điều kiện không đổi, và may rủi không góp phần nào. Các số $r$ và $K$ lớn hơn 0.

*Kết quả.* Số ốc thay đổi với tốc độ
$$ \frac{dN}{dt} = rN\left(1 - \frac{N}{K}\right). $$ {#eq:l1-07-logistic}

*Khi nào mô hình không đúng.* Ở các quần thể nhỏ, nơi may rủi quyết định. Ở nơi thời tiết hay một kẻ thù làm thay đổi các điều kiện. Ở nơi mức đông của năm ngoái mới đáng kể, chứ không phải mức đông của hôm nay.
:::

Đây là mô hình của [[logistic-growth>|tăng trưởng trong môi trường có giới hạn]], còn gọi là tăng trưởng logistic. Pierre-François Verhulst công bố nó năm 1838 [@verhulst1838], và Tập L2 nghiên cứu nó đầy đủ. Số $K$ được gọi là [[carrying-capacity>|sức chứa của môi trường]]. Trong mô hình, đó là số cá thể mà tại đó số sinh bằng số chết. Đó không phải là số lớn nhất có thể có trong ao. Hãy thả 120 con ốc vào: mức tăng là $-24$ con mỗi năm, và số ốc giảm.

Hãy kiểm tra hai đầu của công thức. Khi $N$ nhỏ, $N/K$ gần bằng 0, dấu ngoặc gần bằng 1, và phương trình trở thành $\frac{dN}{dt} = rN$. Đó là sự tăng trưởng không giới hạn của Chương 6. Khi $N = K$, dấu ngoặc bằng 0 và không có gì thay đổi. @fig:l1-07-logistic vẽ ba cách nhìn cái ao.

::: figure fig:l1-07-logistic {fig=l1-07-logistic width=1 alt="Ba đồ thị. Ô a, tính trên mỗi con, theo số ốc từ 0 đến 120: số sinh là một đường nằm ngang ở 1,5 và số chết là một đường đi lên từ 0,5; chúng cắt nhau ở 100 con ốc. Ô b, cả ao: mức tăng là một cái bướu với đỉnh 25 con ốc mỗi năm ở 50 con ốc, và bằng 0 ở 100 con ốc. Ô c, theo thời gian: số ốc đi lên từ 5 theo một đường cong hình chữ S, qua 50 sau khoảng 3 năm và cong về phía một đường gạch ở 100."}
Một cái ao với ba cách nhìn, theo những con số được đặt ra trong bài. (a) Số sinh và số chết trên mỗi con ốc và mỗi năm. Hai đường cắt nhau ở 100 con ốc. (b) Mức tăng của cả ao, tính bằng số ốc mỗi năm. Nó lớn nhất ở một nửa giới hạn. (c) Số ốc theo thời gian. Đường cong dốc nhất ở chỗ cái bướu trong (b) cao nhất. Các đường này là tính toán, không phải số đo.
:::

::: proposition prop:l1-07-fastest-at-half (Tăng nhanh nhất ở một nửa giới hạn)
Cho $r$ và $K$ lớn hơn 0. Trong mô hình của @eq:l1-07-logistic, mức tăng $rN(1 - N/K)$ không bao giờ vượt quá $rK/4$, với mọi số $N$. Nó bằng $rK/4$ khi và chỉ khi $N = K/2$.
:::

::: proof
Hãy đo xem $N$ cách một nửa bao xa, và viết $N = K/2 + x$. Số $x$ dương khi ở trên mức một nửa và âm khi ở dưới. Khi đó $1 - N/K = 1/2 - x/K$, và
$$ rN\left(1 - \frac{N}{K}\right) = \frac{r}{K}\left(\frac{K}{2} + x\right)\left(\frac{K}{2} - x\right) = \frac{r}{K}\left(\frac{K^2}{4} - x^2\right) = \frac{rK}{4} - \frac{r x^2}{K}. $$
Số hạng cuối lấy đi $r x^2/K$. Nó không bao giờ âm, vì $r$ và $K$ lớn hơn 0 và $x^2$ là một bình phương. Vậy mức tăng không bao giờ vượt quá $rK/4$. Nó chỉ đạt giá trị này khi $x = 0$, tức là $N = K/2$.
:::

Với cái ao, $rK/4 = 1 \times 100/4 = 25$ con ốc mỗi năm khi có 50 con, đúng như trong bảng.

## Ao có đầy không?

Để có chính số ốc, bạn có thể đi tới từng bước một năm: 5 con ốc tăng thêm $5 \times 0.95 = 4.8$ con trong năm đầu, và cứ thế. Những bước như vậy thì thô, vì ốc sinh tháng giêng đã có con trước tháng chạp. Với những bước nhỏ tuỳ ý thì có một công thức, và ta chứng minh được nó đi về đâu khi thời gian trôi đi.

::: proposition prop:l1-07-tends-to-limit (Số cá thể tiến tới giới hạn)
Cho $r$, $K$ và số cá thể lúc đầu $N_0$ lớn hơn 0. Khi đó
$$ N(t) = \frac{K}{1 + \dfrac{K - N_0}{N_0}\,e^{-rt}} $$ {#eq:l1-07-solution}
bắt đầu ở $N_0$, tuân theo @eq:l1-07-logistic tại mọi thời điểm $t \ge 0$, và tiến tới $K$ khi thời gian trôi đi. Vậy mọi quần thể của mô hình bắt đầu trên 0 đều tiến tới $K$.
:::

::: proof
Viết $A = (K - N_0)/N_0$ và $D = 1 + A e^{-rt}$, để có $N = K/D$.

*Lúc đầu.* Tại $t = 0$ ta có $e^0 = 1$ và $D = 1 + A = K/N_0$. Vậy $N = K/D = N_0$.

*Độ lớn của $D$.* Nếu $N_0 \le K$ thì $A \ge 0$ và $D \ge 1$. Nếu $N_0 > K$ thì $A$ nằm giữa $-1$ và 0. Vì $e^{-rt}$ lớn nhất là 1, $D$ ít nhất bằng $1 + A$, và số này lớn hơn 0. Vậy ta không bao giờ chia cho 0.

*Phương trình.* Tốc độ thay đổi của $D$ là $-rAe^{-rt} = -r(D - 1)$. Tốc độ thay đổi của $K/D$ bằng $-K/D^2$ nhân với tốc độ thay đổi của $D$, nên
$$ \frac{dN}{dt} = \frac{K}{D^2}\, r(D - 1) = r\,\frac{K}{D}\left(1 - \frac{1}{D}\right) = rN\left(1 - \frac{N}{K}\right), $$
vì $1/D = N/K$.

*Khi thời gian trôi đi.* Khi $t$ tăng, $e^{-rt}$ tiến tới 0, nên $D$ tiến tới 1 và $N = K/D$ tiến tới $K$. Xuất phát từ $N_0$, phương trình chỉ có một nghiệm, một điều mà Tập F5 giải thích, nên không có đường cong nào khác phải lo.
:::

::: example ex:l1-07-pond-time (Khi nào ao đầy một nửa?)
*Bước 1.* Với $N_0 = 5$ và $K = 100$ ta có $(K - N_0)/N_0 = 95/5 = 19$, nên $N(t) = 100/(1 + 19 e^{-rt})$, với $r$ bằng 1 mỗi năm.

*Bước 2.* Ao có 50 con ốc khi $19 e^{-rt} = 1$. Từ đó $rt = \ln 19 = 2.94$, nên $t$ là 2,94 năm.

*Bước 3.* Sau 8 năm có $100/(1 + 19 \times 0.000335) = 99$ con ốc.

*Kết luận.* Ao đầy một nửa sau khoảng 3 năm và gần đầy sau 8 năm.
:::

Bạn ít tin giả thiết nào nhất? Ốc thật được sinh ra, lớn lên và già đi, còn ao thật thì đóng băng. Và may rủi không nhỏ khi chỉ có năm con ốc: khả năng chết trong một năm là hơn một phần ba, nên cả năm con có thể mất trước khi những quả trứng đầu tiên nở. Một khung có chứng minh kiểm tra mô hình chứ không kiểm tra cái ao.

::: simulation sim:l1-07-crowd (Một nghìn cái ao cùng một giới hạn) {sim=crowd}
Chương trình `crowd` thả 5 con ốc vào mỗi ao trong 1 000 cái ao giống hệt nhau. Mọi con số đều tự đặt ra. Mỗi con ốc sinh 1,5 con non mỗi năm. Tốc độ chết là 0,5 mỗi năm khi ao vắng, và tăng theo mức chen chúc cho đến khi bằng tốc độ sinh ở $K = 100$ con. Khi ấy, tính trung bình, một ao tăng thêm $rN(1 - N/K)$ con mỗi năm, với $r = 1$. Ngẫu nhiên định lúc của từng lần sinh và từng lần chết. Chương trình ghi các ao vào `sims/L1/crowd/out/`. Nó còn đo mức tăng ở từng số lượng, như một người làm việc ngoài thực địa. Mức tăng nhanh nhất ở 49,6 con, là 25,0 con mỗi năm. Phương trình cho 25 ở $K/2 = 50$. Sau 20 năm, trung bình là 97,1 con, độ lệch chuẩn là 14,3. Trong 6 ao không còn con ốc nào.

*Điều nó bỏ qua.* Không có mùa, và ốc non sinh con được ngay. Sự chen chúc tác động tức thì và chỉ qua cái chết. Không con ốc nào đến từ ao khác, nên ao đã trống thì trống mãi. Thức ăn, kẻ thù và thời tiết đều nằm trong một con số $K$.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./L1/crowd -k 10`. Phương trình vẫn dừng ở giới hạn 10 con, nhưng sau 20 năm có 272 trong 1 000 ao trống không. Sau đó hãy chạy với `-birth 5.5 -death 4.5`. Tốc độ tăng $r$ và giới hạn $K$ vẫn như lúc đầu. Trước hết hãy nói số ao trống có còn ít như lúc đầu không.
:::

::: check chk:l1-07-new-pond
Một cái ao lớn hơn có $r = 1$ mỗi năm và $K = 400$ con ốc. Khi có bao nhiêu ốc thì mỗi năm nó tăng nhiều nhất, và tăng bao nhiêu con?
:::
