---
title: Một đường khớp tốt và một dự báo sai
source: content/F5-mathematical-models-in-biology/10-epidemics/05-a-good-fit-and-a-wrong-forecast.md
source_hash: "a1800eb6"
translator: agent:f5-ch10
reviewed_by: ""
---

Một mô hình ba ô tạo ra một đường cong hình cái bướu. Các đợt dịch thật cũng tạo ra những đường cong hình cái bướu. Khi hai đường trùng nhau thì điều ấy có ý nghĩa tới đâu? Hai đợt dịch cho câu trả lời, một đợt đau buồn và một đợt nhẹ.

Mùa đông năm 1905 sang năm 1906, Bombay có dịch hạch, như mọi mùa đông trong nhiều năm. Tuần này qua tuần khác, thành phố đếm số người chết. Kermack và McKendrick lấy các số đếm ấy, đặt lên chúng một đường cong trơn rút từ một dạng đơn giản hoá của các phương trình, và đường cong đi sát theo từng tuần [@kermack1927]. Bức hình ấy có mặt trong sách giáo khoa từ đó tới nay. Nhưng dịch hạch ở Bombay trở lại mỗi năm vào cùng một mùa, từ năm 1897 tới ít nhất năm 1911, và nó sống trong chuột và bọ chét của chuột cũng như trong người. Năm 2012, Nicolas Bacaër chỉ ra rằng đường khớp ấy cần những giá trị vô lí đối với thành phố này. Mỗi năm con sóng tắt theo mùa, không phải vì số người có thể mắc bệnh đã vơi đi [@bacaer2012]. Đường cong thì đúng, còn lí do thì sai.

## Ngôi trường

Bây giờ tới 763 nam sinh. Ta có số em nằm giường trong từng ngày của 14 ngày [@outbreaks2019]. Lấy $N = 763$. Hãy để máy tính xoay $\beta$ và $\gamma$ cho tới khi đường cong của $I$ đi sát các chấm hết mức có thể. @fig:f5-10-school-fit (a) cho thấy kết quả.

::: figure fig:f5-10-school-fit {fig=f5-10-school-fit width=1 alt="Phần a: số nam sinh nằm giường trong 14 ngày, vẽ bằng chấm: 3, 8, 26, 76, 225, 298, 258, 233, 189, 128, 68, 29, 14, 4. Một đường cong của mô hình đi sát chúng, với đỉnh khoảng 300 ở ngày 5 đến 6. Phần b: hai cột cho số nam sinh từng mắc bệnh. Số đếm là 512 trong 763 còn mô hình cho 747."}
(a) Số nam sinh nằm giường (chấm, đọc từ một đồ thị in) và đường cong tốt nhất của mô hình (đường liền). (b) Số nam sinh từng mắc bệnh: số đếm được, và con số mà cũng đường cong ấy đưa ra.
:::

Vào một ngày điển hình, đường cong lệch số đếm 16 em: một đường khớp tốt. Các giá trị tốt nhất là $\beta = \qty{1.8}{d^{-1}}$ và $\gamma = \qty{0.46}{d^{-1}}$, nên $R_0 = 3.9$, và một em bệnh trong 2,2 ngày. Những người khác khớp cùng các chấm ấy đã tìm được những giá trị không xa, chẳng hạn một $R_0$ bằng 3,2, trong khoảng từ 2,7 đến 3,9 [@grinsztajn2021].

Dừng lại ở đây thì thật dễ. Nhưng ta còn con số thứ hai, con số mà đường khớp chưa được thấy: 512 em đã mắc bệnh. Mô hình nói gì?

::: example ex:f5-10-school-size (Cũng mô hình ấy, với câu hỏi thứ hai)
Với $R_0 = 3.9$, phương trình $z = 1 - e^{-R_0 z}$ cho $z = 0.979$. Tức là $0.979 \times 763 = 747$ em. Nhà trường đếm được 512, một tỉ lệ $512/763 = 0.67$.

Bây giờ hãy lật ngược câu hỏi. $R_0$ nào ứng với tỉ lệ 0,67? Từ $1 - z = e^{-R_0 z}$ suy ra $R_0 = -\ln(1 - z)/z$, và với tỉ lệ của ngôi trường thì đó là

$$ -\frac{\ln(1 - 0.671)}{0.671} = 1.66. $$

Với 1,66 và vẫn $\gamma$ ấy, đỉnh dịch sẽ tới vào ngày 17 với 71 em nằm giường. Ở ngôi trường, nó tới vào ngày 5 với 298 em.
:::

Vậy đường cong giường bệnh cần $R_0$ gần 4, còn số đếm cuối cùng cần 1,66. Không giá trị nào làm được cả hai: một đường khớp tốt, và một dự báo sai.

## Sai ở đâu?

Hãy quay lại các giả định, từng cái một.

*Các chấm không cho thấy ô $I$.* Mô hình đếm những em có thể lây cho người khác. Các chấm đếm những em nằm giường. Một em có thể lây cho người khác trước khi lên giường, và khi nằm giường em gần như không gặp ai. 512 em ấy đã nằm tổng cộng 1 559 ngày giường, tức ba ngày cho mỗi em, không phải 2,2.

*Có thể một số em đã an toàn sẵn.* Nếu một phần của trường đã có miễn dịch trước khi học kì bắt đầu, thì có ít em để lây hơn, và số còn lại có thể đổ bệnh nhanh. Một nghiên cứu năm 2024 đưa cả hai ý ấy vào. Nó cho căn bệnh một giai đoạn thầm lặng, để các em lên giường sau khi đã bắt đầu lây cho người khác, và cho phép có một phần miễn dịch lúc đầu. Khi ấy đường cong và số đếm khớp nhau, với khoảng 249 em có miễn dịch từ đầu. Các tác giả cũng chỉ ra rằng một mô hình không có bước này thì luôn ra gần 100 phần trăm [@avilov2024].

Đó là một phỏng đoán tốt hơn, và vẫn là một phỏng đoán. Con số 249 không được đo. Nó ra từ một phép khớp, như 2,2 ngày lúc trước. Một xét nghiệm máu của các em trong tuần đầu tháng 1 đã có thể giải quyết xong chuyện này, mà không ai làm.

::: lab lab:f5-10-school-ledger (Cuốn sổ của ngôi trường) {kind=data data=school-influenza-1978 minutes=45}
*Câu hỏi.* Bạn có thể học được gì từ hai dãy số đếm, và không học được gì? Bạn cần một chiếc máy tính bỏ túi.

*Dự đoán của bạn.* Dãy thứ hai đếm những em đã dậy nhưng chưa khoẻ hẳn. Bạn đoán đỉnh của nó rơi vào ngày nào, so với đỉnh của dãy thứ nhất?

| Ngày | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nằm giường | 3 | 8 | 26 | 76 | 225 | 298 | 258 | 233 | 189 | 128 | 68 | 29 | 14 | 4 |
| Đang hồi phục | 0 | 0 | 0 | 0 | 9 | 17 | 105 | 162 | 176 | 166 | 150 | 85 | 47 | 20 |

1. Hãy chia mỗi số nằm giường cho số ngay trước nó, từ ngày 1 đến ngày 5. Các hệ số có bằng nhau không, như trong một sự nhân đôi đều đặn?
2. Cộng hàng các em nằm giường. Chia cho 512. Kết quả có nghĩa gì?
3. Lấy sáu ngày cuối, kể từ ngày 8, và chia mỗi số cho số ngay trước nó. Nếu không có ca mới, mô hình sẽ cho cùng một hệ số mỗi ngày. Có đúng thế không?
4. So các hệ số của bạn ở bước 3 với $e^{-0.46} = 0.63$, là hệ số ứng với $\gamma$ đã khớp khi không có ca mới.

*Điều gì có thể sai.* Các số đếm được đọc từ một đồ thị in, nên mỗi số có thể lệch vài em. Một em được đếm lại trong mỗi ngày nằm giường, nên tổng của hàng không phải là số em.

*Tiếp theo.* Hãy nêu một phép đo mà bạn muốn thêm, và nói xem mỗi kết quả của nó sẽ cho bạn biết điều gì.
:::

::: check chk:f5-10-lab-days
Hãy cho kết quả của bạn ở bước 2 và bước 3 của @lab:f5-10-school-ledger. Kết quả nào chống lại mô hình đơn giản?
:::

::: check chk:f5-10-second-number
Vì sao con số 512 là một phép thử khó hơn cho mô hình so với thêm một ngày đếm số em nằm giường?
:::
