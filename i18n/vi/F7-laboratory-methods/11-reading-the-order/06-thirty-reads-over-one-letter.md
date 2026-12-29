---
title: Ba mươi đoạn đọc trên một chữ
source: content/F7-laboratory-methods/11-reading-the-order/06-thirty-reads-over-one-letter.md
source_hash: "51423d8c"
translator: agent:f7-ch11
reviewed_by: ""
---

Ba mươi người đứng quanh một vụ va xe và được hỏi chiếc xe thứ nhất màu gì. Hai mươi chín người nói xanh dương, một người nói xanh lục. Không nhân chứng nào hoàn hảo. *Cả nhóm* thì tốt hơn nhiều so với từng người, miễn là họ không thoả thuận trước với nhau sẽ nói gì.

Một cái máy cứ 100 chữ sai một chữ sẽ đặt hơn 100 000 chữ sai vào hệ gene của nấm men. Không ai dùng được thứ đó. Vì vậy mỗi chỗ được đọc nhiều lần, bởi những đoạn đọc đến từ các mảnh DNA khác nhau. Người ta đặt chúng chồng lên nhau, và đa số quyết định, như ở @fig:f7-11-depth (a).

## Bao nhiêu đoạn đọc trên mỗi chữ?

::: definition def:f7-11-depth (Độ sâu đọc) {lean="none: a term of laboratory practice"}
**Độ sâu đọc** tại một chữ là số đoạn đọc nằm trên chữ ấy. Độ sâu đọc trung bình của một hệ gene là số tất cả các chữ đã đọc chia cho số chữ của hệ gene.
:::

Gọi $c$ là độ sâu trung bình. Tệp nấm men của phần mở đầu có $8878335$ cặp đoạn đọc, mỗi cặp có hai đầu dài $151$ chữ. Tất cả là $2681257170$ chữ. Hệ gene có $12157105$ chữ, nên
$$ c = 2681257170/12157105 = 220.6 $$
Mỗi chữ được đọc trung bình khoảng 220 lần.

::: figure fig:f7-11-depth {fig=f7-11-depth width=1 alt="(a) Ba mươi thanh xám, các đoạn đọc, nằm dưới nhau ở những chỗ khác nhau. Tất cả cắt qua một cột được đánh dấu. Trong cột có 29 chấm và một dấu chéo. (b) Phần không có đoạn đọc nào, tính bằng phần trăm, theo độ sâu từ 0 đến 5. Một đường đi xuống qua 37 ở độ sâu 1 và 14 ở độ sâu 2. Chín chấm của các đoạn đọc nấm men đi xuống chậm hơn và dừng ở 22 tại độ sâu 2,1."}
Độ sâu làm được gì. (a) Ba mươi đoạn đọc trên một chữ, chỗ bắt đầu được rút thăm; một đoạn đọc (dấu chéo) không đồng ý. (b) Phần của hệ gene không có đoạn đọc nào. Đường: quy tắc. Chấm: các đoạn đọc nấm men đầu tiên của tệp, đến độ sâu 2,1.
:::

## Khi nào đa số sai?

Giả sử tại một chỗ, mỗi đoạn đọc sai với xác suất 0,01, và đoạn nào sai là chuyện may rủi của riêng đoạn ấy. Đa số sai khi ít nhất một nửa số đoạn đọc sai. Để an toàn, hãy cho mọi đoạn đọc sai nói *cùng* một chữ sai. Đó là trường hợp xấu nhất.

Một cách để $k$ trong $n$ đoạn đọc sai, đúng $k$ đoạn này chứ không phải các đoạn khác, có xác suất $0.01^k \times 0.99^{n-k}$. Hãy nhân nó với số cách chọn $k$ đoạn trong $n$ đoạn. Đây là quy tắc nhị thức, giống như quy tắc cho số mặt sáu khi gieo con xúc xắc $n$ lần.

::: example ex:f7-11-majority (Ba đoạn đọc, rồi ba mươi)
*Ba đoạn đọc.* Đa số sai khi hai hoặc ba đoạn sai. Có 3 cách chọn hai đoạn, và một cách lấy cả ba:
$$ 3 \times 0.01^2 \times 0.99 + 0.01^3 = 0.000298 $$
Đó là 3 trong 10 000. Với một hệ gene 12 157 105 chữ, nó vẫn tạo ra khoảng 3 600 chữ sai.

*Năm đoạn đọc.* Phải có ba đoạn trở lên sai. Xác suất là 0,00000985, và nó tạo ra khoảng 120 chữ sai trong hệ gene.

*Ba mươi đoạn đọc.* Phải có ít nhất 15 đoạn sai. Có 155 117 520 cách chọn 15 trong 30, nên số hạng lớn nhất là
$$ 155117520 \times 0.01^{15} \times 0.99^{15} = 1.33 \times 10^{-22} $$
Phần còn lại thêm vào rất ít.
:::

Vậy câu trả lời cho câu hỏi đầu của phần Dự đoán là: chưa đến một lần trong cả hệ gene, còn cách rất xa. [[replication|Phép lặp]] của Tập F4 làm việc của nó ở đây, tại từng chữ.

Con số ấy, $10^{-22}$, phải làm bạn nghi ngờ. Không phép đo nào trong sinh học tốt đến thế. Phép tính thì đúng, nên lỗi phải nằm ở thứ ta đã đưa vào: *đoạn nào sai là chuyện may rủi của riêng đoạn ấy*.

## Những chữ không có đoạn đọc nào

Trung bình ba mươi đoạn đọc không có nghĩa là chỗ nào cũng có ba mươi. Các mảnh rơi như giọt mưa trên vỉa hè. Có viên đá nhận nhiều giọt, có viên không nhận giọt nào.

Bạn đã biết quy tắc này từ Chương 9, Nhân bản DNA. Ở đó các phân tử rơi vào những cái giếng tí hon, và khi trung bình có $c$ phân tử, một phần $e^{-c}$ số giếng vẫn trống. Hãy thay giếng bằng chữ và thay phân tử bằng đoạn đọc. Eric Lander và Michael Waterman đã tính điều đó cho các mảnh của một hệ gene vào năm 1988 [@lander1988].

::: example ex:f7-11-no-read (Thiếu mất bao nhiêu?)
Ở độ sâu 1, số chữ đã đọc bằng số chữ của hệ gene. Vậy mà phần không có đoạn đọc nào là $e^{-1} = 0.368$, hơn một phần ba. Điều đó trả lời câu hỏi thứ hai của phần Dự đoán.

Ở độ sâu 10, phần ấy là $e^{-10} = 0.0000454$. Trong 12 157 105 chữ, đó là
$$ 0.0000454 \times 12157105 = 552 $$
chữ. Ở độ sâu 30, nó chưa đến một chữ trong cả hệ gene.
:::

Quy tắc này có đúng với các đoạn đọc thật không? @fig:f7-11-depth (b) là một phép thử. Chúng tôi thêm dần các đoạn đọc nấm men và đếm những chữ không có đoạn đọc nào. Ở độ sâu 1,16, quy tắc nói 31 phần trăm, và chúng tôi thấy 40. Ở độ sâu 2,09, nó nói 12 phần trăm, và chúng tôi thấy 22. Ở bước nào các điểm cũng nằm trên đường.

Vậy quy tắc là trường hợp *tốt nhất*. Nó đúng khi chỗ nào cũng có cơ hội được đọc như nhau. Thật ra có những đoạn khó bắt hơn, chẳng hạn những đoạn có nhiều hay có ít cặp G và C [@ross2013]. Vì thế người ta dự tính độ sâu lớn hơn mức quy tắc đòi hỏi, và đánh dấu mỗi chỗ có ít đoạn đọc là "chưa đọc".

## Điều mà độ sâu không sửa được

Bây giờ hãy trở lại với các nhân chứng. Ba mươi nhân chứng không giúp được gì nếu tất cả đã nhìn qua cùng một tấm kính màu lục.

*Cùng một lỗi trong mọi đoạn đọc.* Hãy lấy một dãy mười hai chữ giống nhau và các đoạn đọc qua lỗ (@ex:f7-11-read-the-run-curve). Trong 82 đoạn đọc trên những dãy như thế, 29 đoạn cho mười hai chữ, 39 đoạn cho ít hơn và 14 đoạn cho nhiều hơn. Hãy lấy 100 đoạn đọc trên một dãy như vậy. Khoảng 48 đoạn sẽ nói "ngắn hơn" và khoảng 35 đoạn sẽ nói "mười hai". Nếu phần lớn các đoạn nói "ngắn hơn" cùng cho là mười một, thêm đoạn đọc cũng không làm cuộc bỏ phiếu tốt hơn. Nó chỉ *chắc chắn hơn về câu trả lời sai*.

*Một chỗ mà các đoạn đọc không khớp được.* Một hệ gene có những đoạn xuất hiện hai lần hay nhiều lần, giống nhau từng chữ. Một đoạn đọc ngắn từ một chỗ như thế khớp với mọi bản sao, và không ai nói được nó thuộc về đâu [@treangen2012]. Trong số đếm của chúng tôi, 184 544 trong 228 578 đoạn đọc ngắn tìm được một chỗ chắc chắn. Thứ giúp được là một đoạn đọc dài hơn bản sao, để nó vươn tới những chữ khác nhau ở hai bên.

*Một lỗi có trước khi đọc.* Nếu DNA được chép trước, và bản chép đầu tiên có một chữ sai, thì mọi con cháu của nó mang chữ ấy. Đây là [[pseudoreplication|giả lặp]] của Tập F4: ba mươi đoạn đọc của một phân tử đã được chép là một nhân chứng nói ba mươi lần.

Chống lại những lỗi như vậy cần một phương pháp *loại* khác, loại sai ở chỗ khác. Đoạn đọc ngắn giỏi ở các dãy, và đoạn đọc dài giỏi ở các bản sao. Vì thế người ta hay dùng cả hai trên cùng một DNA.

*Người đọc đòi xem gì?* Cách đọc cùng với năm của nó. Độ sâu cùng với những chỗ thấp nhất, chứ không chỉ con số trung bình. Phần các đoạn đọc không tìm được chỗ, và số lỗi trên một DNA đã biết. Việc ghép cả hệ gene từ những đoạn đọc như thế là chủ đề của Tập G3.

::: check chk:f7-11-five-five
Ở một chỗ có mười đoạn đọc nằm trên một chữ. Năm đoạn nói A và năm đoạn nói C. Lỗi của mỗi đoạn đọc là 0,01. Đây có thể là ngẫu nhiên không? Hãy nêu hai nguyên nhân khác.
:::

::: check chk:f7-11-depth-two
Theo quy tắc, ở độ sâu 2 phần nào của hệ gene không có đoạn đọc nào? Các chấm trong @fig:f7-11-depth (b) nằm cao hơn. Hãy nêu một lí do.
:::
