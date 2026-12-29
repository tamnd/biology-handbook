---
title: Cuốn sách đọc ngược
source: content/F7-laboratory-methods/14-weighing/06-the-book-read-backwards.md
source_hash: "b6b382c0"
translator: agent:f7-ch14
reviewed_by: ""
---

Trong một bài kiểm tra, bao nhiêu học sinh trong lớp đoán mò? Cô giáo cài vào vài câu hỏi về một vị vua chưa từng tồn tại. Ai đánh dấu chọn một năm cho ông vua ấy thì đã đoán mò. Điều đó không nói gì về riêng một dấu chọn nào ở những câu hỏi thật. Nhưng *số* dấu chọn ở ông vua giả cho biết trong lớp có bao nhiêu sự đoán mò.

Một phép tìm kiếm luôn có một nghi phạm đứng đầu, ngay cả với một phổ toàn nhiễu. Với 80 000 phổ thì không ai xem được từng cái. Người ta kẻ một vạch ở một mức điểm, và những cái tên trên vạch đi vào bài báo. Bao nhiêu tên trong đó là sai?

## Những trình tự mà không tế bào nào làm ra

Hãy lấy từng peptide của cuốn sách và đảo ngược nó, nhưng để chữ cuối ở nguyên chỗ, để nó vẫn trông như một mảnh từ trypsin. Peptide NTDGSTDYGILQINSR của ta trở thành SNIQLIGYDTSGDTNR.

Trình tự mới có cùng độ dài, cùng các chữ và cùng khối lượng. Nó qua vòng một của phép tìm kiếm dễ như trình tự thật. Nhưng không tế bào nào làm ra nó, hoặc hầu như không bao giờ. Nếu một phổ tìm thấy nghi phạm tốt nhất ở đây, thì cái tên là sai, và ta biết điều đó mà không cần nhìn.

Với phổ của @fig:f7-14-spectrum, peptide đảo ngược trúng một trên 30, chỉ có chữ R ở cuối. Vậy một phổ tốt về với tên thật của nó. Một phổ xấu không có tên thật nào trong tầm với, và sự may rủi quyết định.

::: definition def:f7-14-target-decoy (Tìm kiếm có mồi nhử) {lean="none: a term of laboratory work"}
**Tìm kiếm có mồi nhử** tìm cho mỗi phổ trong một cuốn sách gồm hai nửa cùng cỡ. Một nửa có các trình tự thật, gọi là đích. Nửa kia có những trình tự mà không tế bào nào làm ra, gọi là mồi nhử, chẳng hạn chính các trình tự thật đọc ngược. Số cặp khớp ở nửa mồi nhử ước lượng số cặp khớp sai ở nửa thật.
:::

Joshua Elias và Steven Gygi nghiên cứu kĩ điều này năm 2007 và thử xem nó có thể hỏng ở đâu [@eliasgygi2007]. Trước họ đã có người dùng trình tự đảo ngược. Một bài viết sau này của hai tác giả gọi đó là cách đơn giản nhất và phổ biến nhất để làm ra nửa thứ hai [@eliasgygi2010].

## Vì sao so được hai nửa với nhau

Một cặp khớp sai không có lí do gì để thích nửa nào hơn. Hai nửa lớn bằng nhau, có cùng những khối lượng và cùng những chữ cái. Vậy một cặp khớp sai giống như một đồng xu rơi vào "thật" hoặc vào "ngược". Đó là toàn bộ giả định, phần còn lại là phép đếm.

::: proposition prop:f7-14-decoys-count-the-wrong (Nửa đọc ngược đếm các tên sai)
Giả sử không có cặp khớp đúng nào nằm ở nửa đọc ngược, và mỗi cặp khớp sai trên một mức điểm đã chọn rơi vào nửa thật hay vào nửa đọc ngược với xác suất 1/2 cho mỗi bên. Khi ấy giá trị kì vọng của số cặp khớp sai ở nửa thật bằng giá trị kì vọng của số cặp khớp ở nửa đọc ngược.
:::

::: proof
Gọi $W$ là số cặp khớp sai trên mức điểm ấy, tính cả hai nửa. Trước hết coi $W$ là đã biết.

Với cặp khớp $i$, cho $R_i = 1$ khi nó rơi vào nửa thật, và $R_i = 0$ khi không. Đặt $D_i = 1 - R_i$, số này bằng 1 khi cặp rơi vào nửa đọc ngược.

Theo giả định, mỗi số trong hai số ấy có giá trị 1 với xác suất 1/2. Vậy giá trị kì vọng của $R_i$ là $1 \times 1/2 + 0 \times 1/2 = 1/2$, và của $D_i$ cũng thế.

Số cặp khớp sai ở nửa thật là tổng của tất cả các $R_i$. Các giá trị kì vọng cộng được với nhau. Vậy giá trị kì vọng của nó là $W \times 1/2 = W/2$.

Số cặp khớp sai ở nửa đọc ngược là tổng của tất cả các $D_i$, với giá trị kì vọng cũng bằng $W/2$. Và vì không có cặp khớp đúng nào nằm ở đó, đây là *tất cả* các cặp khớp của nửa đọc ngược.

Vậy với mỗi giá trị của $W$, hai số kì vọng bằng nhau. Trong một lần chạy thật, chính $W$ cũng tuỳ may rủi. Hai số bằng nhau ở mỗi giá trị của $W$ thì trung bình của chúng trên mọi giá trị ấy lại bằng nhau, và đó là điều phải chứng minh.
:::

Phép chứng minh này là toán học về một mô hình. Các cặp khớp của một lần chạy thật có tuân theo giả định hay không là câu hỏi cho một phép thử, không phải cho một chứng minh.

Gọi $n$ là số tên trên vạch ở nửa thật, và $d$ là số tên trên vạch ở nửa đọc ngược. Khoảng $d$ trong số $n$ tên là sai, và tỉ lệ tên sai là khoảng $d/n$. Các nhà thống kê gọi tỉ lệ kì vọng ấy là [[false-discovery-rate>|tỉ lệ phát hiện sai]], viết tắt là FDR.

::: check chk:f7-14-pure-noise
Một sợi cáp bị lỏng, và cả 10 000 phổ của một lần chạy đều là nhiễu. Bạn chờ bao nhiêu cặp khớp tốt nhất ở mỗi nửa? $d/n$ bằng bao nhiêu, và nó cho bạn biết điều gì?
:::

## Một vạch ở 1 phần trăm

@fig:f7-14-decoys cho thấy một danh sách 10 000 phổ. Đây là một ví dụ với số đặt ra, từ một chương trình nhỏ biết trước sự thật: 4 000 phổ có tên thật và 6 000 phổ không có.

::: figure fig:f7-14-decoys {fig=f7-14-decoys width=1 alt="Hai biểu đồ cột trên cùng một trục điểm từ 0 đến 100. Phía trên, các cặp khớp ở nửa thật có một quả đồi cao quanh 20 và một quả đồi rộng quanh 62. Phía dưới, các cặp khớp ở nửa đọc ngược có một quả đồi, quanh 20. Một đứt nét đứng ở 47. Bên phải nó có 3 608 cặp khớp thật và 32 cặp đọc ngược."}
Điểm của 10 000 phổ tự đặt. Phía trên là các cặp khớp ở nửa thật, phía dưới là ở nửa đọc ngược. Quả đồi bên trái phía trên có ảnh gương ở phía dưới, nên nó gồm những tên sai. Quả đồi bên phải không có ảnh nào.
:::

::: example ex:f7-14-one-percent (Kẻ vạch ở đâu, với số đặt ra)
Với mỗi vạch, hãy đếm các cặp khớp có điểm bằng hoặc cao hơn.

| Vạch ở | Nửa thật, $n$ | Nửa đọc ngược, $d$ | $d/n$ theo phần trăm | Sai thật sự trong $n$ |
| --- | --- | --- | --- | --- |
| 0 | 7 008 | 2 992 | 42,7 | 3 008 |
| 30 | 4 363 | 403 | 9,2 | 376 |
| 40 | 3 953 | 86 | 2,2 | 75 |
| 46 | 3 667 | 38 | 1,04 | 25 |
| 47 | 3 608 | 32 | 0,89 | 20 |
| 60 | 2 269 | 8 | 0,35 | 2 |

*Vạch.* Ở 46 tỉ lệ còn trên 1 phần trăm, và ở 47 nó xuống dưới: $32/3608 = 0.0089$. Vậy danh sách "sai nhiều nhất 1 phần trăm" bắt đầu ở điểm 47 và có 3 608 tên.

*Hãy nhìn cột cuối.* Một phòng thí nghiệm thật không có cột này. Nửa đọc ngược nói 32, còn sự thật là 20 tên sai. Một số đếm gần 30 tản ra khoảng $\sqrt{30} \approx 5$ về mỗi phía, và số tên sai cũng tản. Ở đây ước lượng cao quá. Một lần chạy khác có thể lệch về phía kia.

*Điều cần nhớ.* Trong 4 000 tên thật, $3608 - 20 = 3588$ có trong danh sách, và 412 bị mất. Vạch không tách đúng khỏi sai. Nó ấn định bao nhiêu cái sai mà bạn chấp nhận.
:::

::: check chk:f7-14-draw-a-line
Một danh sách có 1 500 tên ở nửa thật và 30 ở nửa đọc ngược trên điểm 35, và có 1 200 cùng 6 trên điểm 45. Tỉ lệ tên sai ước lượng là bao nhiêu trong mỗi trường hợp? Vạch chặt hơn làm mất khoảng bao nhiêu tên đúng?
:::

::: simulation sim:f7-14-match (Đếm những tên sai bằng các peptide đọc ngược) {sim=match}
Chương trình `match` so các phổ khối tự đặt ra với 73 peptide thật của hai protein nấm men, Hsp104 và Pgk1, và với chính 73 peptide ấy đọc ngược. Điểm của một peptide là số mảnh của nó có một vạch ở đúng chỗ, và peptide có điểm cao nhất thắng. Chương trình ghi kết quả vào `sims/F7/match/out/`. Với 10 000 phổ ngẫu nhiên, nửa thật thắng 5 016 lần và nửa đọc ngược thắng 4 984 lần, và mọi peptide thắng đều sai. Trong bộ thứ hai gồm 10 000 phổ, một nửa là phổ đúng. Ở đó 3 581 peptide thật thắng với điểm từ 5 trở lên, bên cạnh 174 peptide đọc ngược. Chương trình biết sự thật: 171 trong số peptide thật ấy là sai. Vậy số peptide đọc ngược thắng cho biết có bao nhiêu tên sai, nhưng không cho biết đó là những tên nào. Từ điểm 7 trở lên có 2 095 peptide thật và 6 peptide đọc ngược thắng, và 1 peptide thật là sai.

*Điều nó bỏ qua.* Vạch thật có chiều cao, còn peptide thật có thể mang nhiều hơn một điện tích và mất đi những phần nhỏ. Máy thật cân cả peptide trước, và phép tìm chỉ so những peptide có khối lượng gần bằng thế. Danh sách thật có nhiều nghìn peptide. Một tên sai cũng có thể là một peptide thật giống với peptide đúng, và nửa đọc ngược không đếm tốt những lỗi như vậy.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F7/match -true 0.1`. Trước hết hãy nói điểm 5 có còn tốt như trước không. Bây giờ 187 peptide đọc ngược đứng cạnh 861 peptide thật, khoảng một trên năm, còn trước đó là một trên hai mươi. Sau đó hãy chạy với `-peaks 200` và tìm điểm mà từ đó số peptide đọc ngược thắng nhiều nhất là 1 phần trăm.
:::

## Điều mà cuốn sách ngược không thấy

"FDR 1 phần trăm" có trong nhiều bài báo dùng phương pháp này. Đó là một câu tốt, và nó nói ít hơn vẻ ngoài của nó.

*Nó không nói tên nào.* Khoảng 1 tên trong 100 là sai, và danh sách không đánh dấu tên ấy. Nếu tin mới của một bài báo dựa trên *một* phổ, thì 1 phần trăm của cả danh sách không an ủi được gì. Hãy xin xem chính phổ đó.

*Nó chỉ đếm những đồng xu.* Mệnh đề cần một cặp khớp sai rơi vào hai nửa với cùng xác suất. Một peptide có một chữ bị thay đổi thì giống người họ hàng thật của nó ở nửa thật, và không giống gì ở nửa đọc ngược. Một cái sai như thế không được đếm.

*Nó đếm tên của peptide.* Các tên đúng chồng lên nhau ở vài trăm hay vài nghìn protein, còn mỗi tên sai thường rơi vào một protein riêng. Vì thế tỉ lệ *protein* sai lớn hơn tỉ lệ peptide sai (@exr:f7-14-from-names-to-proteins). Một bài báo cũng nên cho một giá trị ở mức protein.

*Nó không hỏi peptide từ đâu đến.* Keratin từ một ngón tay cho một tên đúng với điểm cao. Phép tìm kiếm đã làm xong việc của nó, và vảy da quả có ở trong ống. Ở đây bạn cần mẫu trắng. Câu chuyện tiếp theo xoay quanh chính điểm này.

## Những peptide từ một mẩu xương 68 triệu năm

Năm 2007, John Asara, Mary Schweitzer và các cộng sự báo cáo những peptide từ một mẩu xương *Tyrannosaurus rex*, 68 triệu năm tuổi [@asara2007]. Những cái tên là các mảnh của [[collagen>|collagen]], protein làm nên các sợi thừng trong xương, và chúng giống collagen của chim. Nếu chúng đứng vững, cây họ hàng của khủng long có thể được kiểm tra bằng phân tử.

Hai câu hỏi nảy ra, và ta tách chúng riêng. *Các tên có đúng không?* Và nếu đúng, *collagen ấy có phải của khủng long không?*

::: evidence ev:f7-14-rex-peptides (Có peptide của khủng long ở đó không?)
*Câu hỏi.* Các phổ từ mẩu xương có cho thấy collagen không, và nó có già bằng mẩu xương không?

*Phương pháp.* Một dịch chiết xương được cắt bằng trypsin và đem đo. Các phổ được tìm trong những trình tự đã biết và trong những trình tự collagen dựng ra từ các họ hàng đang sống [@asara2007].

*Đối chứng.* Về sau cả 31 367 phổ được công bố. Người khác có thể tìm lại bằng các chương trình khác, với trình tự đảo ngược và với danh sách những thứ bẩn thường gặp [@bern2009].

*Kết quả.* Một số tên đứng vững, một số thì không. Marshall Bern và các cộng sự đếm được bảy peptide collagen đã được nêu. Họ xác nhận ba peptide với điểm tốt và peptide thứ tư với điểm yếu. Họ còn tìm thấy một peptide thuộc haemoglobin của chim [@bern2009].

*Loại trừ.* Ý cho rằng toàn bộ phát hiện là nhiễu có dán tên.

*Còn bỏ ngỏ.* Collagen đến từ đâu. Không điểm số nào nói được tuổi của một peptide.
:::

Câu hỏi thứ nhất được đặt ra ngay. Pavel Pevzner và các cộng sự viết rằng giữa hàng nghìn phổ, những cặp khớp như thế có thể do tình cờ, và họ xin toàn bộ dữ liệu [@pevzner2008]. Các tác giả đáp rằng hai chương trình tìm kiếm thấy các cặp khớp có ý nghĩa, và những peptide làm ra trong phòng thí nghiệm cho phổ giống các phổ từ mẩu xương [@asara2008]. Rồi họ công bố dữ liệu, và nhờ thế câu hỏi có thể được trả lời.

Câu hỏi thứ hai khó hơn. Mike Buckley và các cộng sự xem những dấu hiệu khác của collagen già, chẳng hạn sự hư hỏng từ từ của nó. Bằng chứng cho *T. rex* không qua được, còn bằng chứng cho một con voi răng mấu trong cùng bài báo thì qua [@buckley2008]. Bern và các cộng sự ghi nhận rằng các mẫu đà điểu đã được chạy trong cùng phòng thí nghiệm hơn một năm trước đó. Họ gọi việc nhiễm bẩn là một câu hỏi gai góc có thể không bao giờ ngã ngũ [@bern2009].

Các tác giả đi tiếp với công trình mới. Năm 2009 họ báo cáo collagen từ một con khủng long mỏ vịt, *Brachylophosaurus canadensis*, 80 triệu năm tuổi [@schweitzer2009]. Năm 2017 họ đo vật liệu mới của mẩu xương ấy, trong những căn phòng chưa từng có xương của loài đang sống nào. Họ chạy kèm các mẫu trắng và các mẫu đá xung quanh. Họ tìm thấy tám peptide collagen, và không thấy peptide nào trong mẫu trắng, và họ viết rằng nhiễm bẩn là rất khó xảy ra [@schroeter2017].

Cùng năm ấy, Buckley và các cộng sự đo xương của ba con đà điểu. Tất cả các peptide được nêu cho hai loài khủng long đều khớp với chúng, trừ một. Họ viết rằng không thể loại trừ sự nhiễm bẩn [@buckley2017].

Vậy câu chuyện đang ở đâu? Các đối chứng tốt lên sau mỗi vòng. Collagen có thể tồn tại suốt 70 triệu năm hay không thì vẫn còn bỏ ngỏ. Câu chuyện này dạy ta phải hỏi gì. Cuốn sách ngược cho biết một cái tên có đúng không. Còn peptide ấy có từ mẩu xương này không, thì chỉ một mẫu trắng, một căn phòng sạch, một phòng thí nghiệm thứ hai và một loại bằng chứng thứ hai mới nói được.

::: check chk:f7-14-two-questions
Mỗi thứ sau đây trả lời câu hỏi nào trong hai câu?

1. Một phép tìm kiếm trong cuốn sách đọc ngược.
2. Một mẩu đá quanh mẩu xương, được xử lí như mẩu xương.
3. Một peptide làm ra trong phòng thí nghiệm có phổ trông giống hệt.
:::
