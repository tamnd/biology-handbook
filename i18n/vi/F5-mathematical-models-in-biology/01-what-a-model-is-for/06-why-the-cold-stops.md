---
title: Vì sao bệnh cảm dừng lại
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/06-why-the-cold-stops.md
source_hash: "4898021d"
translator: agent:f5-ch01
reviewed_by: ""
---

Ngày 20 trên tàu. Một thợ đốt lò vẫn còn ho trong bữa sáng, và 16 người ngồi quanh các bàn chưa hề bị cảm. Người thợ ho, và chẳng có gì xảy ra. Vào ngày đầu tiên, cũng tiếng ho ấy hẳn đã trúng một ai đó. Điều gì đã thay đổi? Trong mười người mà người thợ gặp, hai người còn có thể lây, và tám người kia đã khỏi rồi.

## Đếm từ phía một người bệnh

Hãy hỏi hai câu về một người bệnh trong một ngày. Người này lây cho bao nhiêu người khác? Và đến tối nay bao nhiêu phần của cơn bệnh đã qua? Mô hình trả lời cả hai. Con số thứ nhất là $\beta S/N$. Con số thứ hai là $\gamma$, vì mỗi ngày 0,4 số người bệnh khỏi. @fig:f5-01-why-it-stops so hai con số ấy trong ba ngày.

::: figure fig:f5-01-why-it-stops {fig=f5-01-why-it-stops width=1 alt="Ba khung, mỗi khung có một người đang ho giữa một vòng mười người. Khung a, ngày 0: cả mười là vòng tròn rỗng, chưa mắc; các thanh ghi mới mắc 0,76, khỏi 0,40. Khung b, ngày 7: năm rỗng, hai đặc, ba gạch chéo; các thanh 0,38 và 0,40. Khung c, ngày 20: hai rỗng, tám gạch chéo; các thanh 0,13 và 0,40."}
Một người bệnh và mười người khác mà người này gặp, vào ba ngày. Các thanh so lượng mà một người bệnh thêm vào trong một ngày với lượng mà việc khỏi bệnh lấy đi. Các vòng được làm tròn thành người nguyên.
:::

Vào ngày đầu, một người bệnh thêm 0,76 ca mới trong khi 0,40 cơn bệnh kết thúc, nên số người bệnh tăng. Gần ngày 7 hai con số cắt nhau. Sau đó mỗi người bệnh được thay bằng ít hơn một người, nên số người bệnh co lại. Bệnh cảm không cần hết sạch nạn nhân. Nó chỉ cần nạn nhân đủ hiếm.

::: proposition prop:f5-01-turning-point (Khi nào số người bệnh tăng) {lean="none: two lines of algebra; Chapter 10, Epidemics, states the general result"}
Trong mô hình con tàu, cho $\beta$ và $N$ lớn hơn 0, và cho có người đang bệnh, tức là $I$ lớn hơn 0. Khi ấy $I$ tăng tại thời điểm đó đúng khi
$$ S > \frac{\gamma N}{\beta}, $$
nó giảm khi $S$ nhỏ hơn con số này, và nó đứng yên khi hai bên bằng nhau.
:::

::: proof
Lấy phương trình ở giữa của @eq:f5-01-ship-rates. Cả hai số hạng của nó đều chứa $I$, nên hãy đưa $I$ ra ngoài:
$$ \frac{\mathrm{d}I}{\mathrm{d}t} = \Bigl( \beta \, \frac{S}{N} - \gamma \Bigr) I. $$
Vì $I$ lớn hơn 0, dấu của tích là dấu của ngoặc. Ngoặc lớn hơn 0 đúng khi $\beta S/N > \gamma$. Nhân hai vế với $N$ rồi chia cho $\beta$. Cả hai đều lớn hơn 0, nên dấu $>$ giữ nguyên. Với $<$ hay $=$, cũng các bước ấy cho hai trường hợp còn lại.
:::

::: example ex:f5-01-fifty (Con số cho con tàu)
$$ \frac{\gamma N}{\beta} = \frac{\qty{0.4}{d^{-1}} \times 100}{\qty{0.8}{d^{-1}}} = 50. $$
Các đơn vị triệt tiêu nhau, còn lại 50 người. Ở @fig:f5-01-ship-run, đỉnh nằm ở chỗ $S$ đi qua 50, giữa ngày 6 với $S = 55.4$ và ngày 7 với $S = 47.0$.

*Một giới hạn để kiểm tra.* Cho cơn bệnh ngắn đến mức $\gamma$ lớn hơn $\beta$. Khi ấy $\gamma N/\beta$ lớn hơn $N$, và $S$ không bao giờ vượt nó được. Một bệnh cảm qua đi trước khi kịp lây thì không gây thành dịch.
:::

Hãy nhìn lại dự đoán đầu tiên của bạn. Trong mô hình không ai có quả tim khoẻ hay cái áo ấm, vậy mà 16 người vẫn thoát. Vậy *không cần* đến những thứ trời cho ấy để giải thích vì sao có người vẫn khoẻ. Đó là 16 người nào thì mô hình không nói.

## Giải thích

Đây là cách dùng thứ ba của một mô hình. Nó *giải thích* khi kết quả đi ra từ những phần mà bạn chỉ tay vào được, và khi bạn nói được điều gì xảy ra nếu một phần thay đổi. Đường thẳng của dế không có những phần như thế. Con tàu giải thích được một điều và hầu như không dự đoán được gì. Bạn sẽ thua nếu đánh cuộc rằng "đúng 20 người bệnh vào ngày 7". Nhưng lí do vì sao nó dừng thì không phụ thuộc vào những con số chính xác.

::: compare cmp:f5-01-three-uses (Ba điều bạn có thể đòi ở một mô hình)
| | Mô tả | Dự đoán | Giải thích |
| --- | --- | --- | --- |
| Câu hỏi | Nó đã ra sao? | Tôi sẽ thấy gì ở chỗ chưa nhìn? | Vì sao nó xảy ra, và nếu tôi đổi một phần thì sao? |
| Nó cần gì | ít con số, sát với dữ liệu | một lần kiểm tra trên dữ liệu nó chưa thấy | những phần thay cho các vật có thật |
| Nó hỏng khi | dữ liệu bị đọc sai | dữ liệu mới không khớp | trong tự nhiên các phần hoạt động khác |
:::

Một mô hình có thể làm được một trong ba điều mà không làm được các điều kia. Vậy một câu như "đây là một mô hình tốt" vẫn chưa xong. Tốt cho việc gì? Joshua Epstein đã viết một danh sách 16 lí do để dựng một mô hình ngoài việc dự đoán. Giải thích là lí do đầu tiên, và lí do thứ hai là mô hình có thể cho bạn biết *cần đo gì tiếp theo* [@epstein2008].

## Đủ chưa phải là chứng minh

Mô hình cho thấy rằng việc thiếu nạn nhân mới là *đủ* để kết thúc một trận dịch. Nó không cho thấy rằng đó *đã là* lí do trên một con tàu nào đó.

Giả sử một người bạn nói rằng mầm bệnh đã yếu đi. Vào ngày 0 mỗi người bệnh lây cho 0,76 người khác, vào ngày 7 chỉ 0,38 và vào ngày 20 chỉ 0,13. Hãy đặt những con số này vào mũi tên *lây*, và bạn được đúng đường cong ấy, đến tận chữ số cuối. Có nhìn chằm chằm vào đường cong bao lâu cũng không phân định được.

Kermack và McKendrick so mô hình của họ với số người chết vì dịch hạch ở Bombay năm 1906, và đường cong khớp tốt đến mức nhiều sách giáo khoa in lại nó. Hơn 80 năm sau, Nicolas Bacaër xem lại các báo cáo cũ. Dịch hạch đã đến Bombay mỗi năm, từ 1897 đến ít nhất là 1911, luôn vào cùng một mùa. Vậy trận dịch năm 1906 kết thúc vì mùa của nó kết thúc, Bacaër lập luận, chứ không phải vì còn ít người để lây [@bacaer2012].

Làm sao phân định giữa hai lời giải thích? Hãy tìm một chỗ mà chúng nói khác nhau. Trong câu chuyện của người bạn, bệnh cảm yếu vào ngày 20. Trong câu chuyện của bạn, nó vẫn mạnh như trước, và chỉ có con tàu là thay đổi. Vậy hãy nhìn vào chính bệnh cảm: trong mũi một người mắc vào ngày 20 có nhiều mầm bệnh như ở ngày 1 không? Bây giờ mô hình đã cho bạn biết phải đo gì. Chương 15, Phê phán mô hình, nói về những phép đo như thế.

::: check chk:f5-01-bigger-ship
Một con tàu khác có 1 000 người, với $\beta$ và $\gamma$ như cũ. Khi $S$ bằng bao nhiêu thì số người bệnh bắt đầu giảm? Đó là một *phần* lớn hơn hay nhỏ hơn của số người trên tàu?
:::
