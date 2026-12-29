---
title: Một cổng là một quyết định
source: content/F7-laboratory-methods/15-one-cell-at-a-time/03-a-gate-is-a-decision.md
source_hash: "4fc79b8e"
translator: agent:f7-ch15
reviewed_by: ""
---

Trên màn hình có hàng nghìn chấm. Có người đưa ngón tay lướt trên mặt kính và khép một đường quanh một đám mây chấm. Máy viết một con số bên cạnh: 40 phần trăm. Ngón tay mất hai giây, và con số ấy đi vào bài báo.

Vì sao phải vẽ một đường? Vì không phải sự kiện nào cũng là một tế bào mà bạn hỏi đến. Có cái là bụi. Có cái là cặp. Có cái là tế bào chết, mà tế bào chết thường tự phát một ánh sáng mờ. Trước khi nói "40 phần trăm số tế bào có màu xanh", bạn phải nói 40 phần trăm của cái gì.

::: definition def:f7-15-gate (Cổng) {lean="none: the name of a rule for choosing data"}
Một **cổng trong phép đo dòng chảy** là một quy tắc, vẽ thành một đường hay một hình khép kín trên biểu đồ, cho biết những sự kiện nào được đếm ở bước sau. Các sự kiện ở ngoài vẫn nằm trong tệp, và việc đếm đi tiếp mà không có chúng.
:::

## Ba biểu đồ, lần lượt từng cái

Hãy theo 10 000 sự kiện qua @fig:f7-15-three-gates. Đây là số liệu tự đặt từ một chương trình nhỏ, nên ta biết sự thật: 40 phần trăm số tế bào đơn còn sống có màu xanh.

*Tế bào nguyên.* Biểu đồ thứ nhất có ánh sáng trước và ánh sáng bên. Những sự kiện nhỏ và yếu ở góc là bụi và mảnh vỡ. Đường A bỏ chúng ra và giữ cả đám mây: 8 501 sự kiện.

*Tế bào đơn.* Biểu đồ thứ hai có diện tích và chiều cao của xung. Một tế bào đơn nằm trên một dải dốc. Một cặp có diện tích gấp đôi ở cùng chiều cao, nên nằm dưới dải ấy. Nó bị bỏ ra, và còn lại 7 503 sự kiện.

*Tế bào sống.* Người ta đã thêm một thuốc nhuộm đỏ không qua được màng của tế bào khoẻ. Tế bào nào có màng không còn làm việc thì nhận thuốc vào và hoá đỏ. Các tế bào dưới vạch không đỏ: 6 805 sự kiện.

*Tế bào xanh.* Vạch cuối cùng cắt số này làm hai. Bên phải nó là 2 701 sự kiện.

::: figure fig:f7-15-three-gates {fig=f7-15-three-gates width=1 alt="Ba biểu đồ chấm xếp thành hàng. 1: ánh sáng bên theo ánh sáng trước, bụi ở góc dưới bên trái. Đường liền A bao cả đám mây tế bào, đường đứt B chỉ bao nửa dưới của nó. 2: chiều cao theo diện tích, các tế bào đơn trên một dải dốc và các cặp dính ở dưới dải. 3: đỏ theo xanh, tế bào chết ở trên, bên dưới là một đám tối và một đám xanh. Phía dưới: A giữ 8 501, 7 503, 6 805 và 2 701 sự kiện, 40 phần trăm; B giữ 4 026, 4 026, 3 466 và 720, 21 phần trăm."}
Cùng 10 000 sự kiện với hai lựa chọn cho cổng thứ nhất. Dưới các biểu đồ là số sự kiện còn lại sau mỗi cổng. Cổng A lấy cả đám mây tế bào, cổng B chỉ lấy nửa nhỏ hơn. Số liệu tự đặt; các biểu đồ chỉ vẽ khoảng một phần mười bốn số sự kiện.
:::

::: example ex:f7-15-two-answers (Một tệp, hai câu trả lời)
Với cổng A, tỉ lệ tế bào xanh là
$$ \frac{2701}{6805} = 0.40. $$
Bây giờ có người vẽ cổng thứ nhất chặt hơn. Họ vẽ đường B, và cũng những bước ấy nay giữ lại 4 026, 4 026 và 3 466 sự kiện. (Các cặp thì lớn, nên đường B đã loại chúng ngay từ đầu.) Trong số cuối cùng có 720 sự kiện xanh:
$$ \frac{720}{3466} = 0.21. $$
Vẫn ống ấy, máy ấy và tệp ấy. Bốn mươi phần trăm đã thành 21.
:::

Chuyện gì đã xảy ra? Trong mẻ cấy này các tế bào xanh lớn hơn một chút, như thường thấy ở tế bào sau khi đổi thức ăn. Cổng B lấy những tế bào nhỏ. Thế là nó đã chọn theo chính thứ cần đo, mà không nói một lời nào về ánh sáng xanh. Tập H4 có một cái tên cho một thứ ba ẩn mình buộc hai thứ khác vào nhau, đó là [[confounding>|gây nhiễu]].

Câu trả lời thứ hai có sai không? Nó là câu trả lời đúng cho một câu hỏi khác: bao nhiêu trong số các tế bào nhỏ có màu xanh? Lỗi bắt đầu khi bài viết ghi "trong số các tế bào".

Xét riêng việc đếm thì độ bất định rất nhỏ: với 6 805 tế bào, [[standard-error|sai số chuẩn]] là 0,6 điểm phần trăm. Bước từ cổng này sang cổng kia là 19 điểm. Đây là [[systematic-error|một độ lệch đều về một phía]], và đếm bao nhiêu tế bào cũng không chữa được nó.

Mỗi cổng làm gì cho câu trả lời? Hãy bỏ một cổng ra rồi đếm lại. Không có cổng tế bào đơn thì tỉ lệ là 43 phần trăm, vì một tế bào tối đi cạnh một tế bào xanh được tính là xanh. Không có cổng tế bào sống thì cũng là 43 phần trăm, do ánh sáng mờ của tế bào chết. Với một mẫu có nhiều tế bào chết thì độ dịch sẽ lớn.

::: pitfall pit:f7-15-red-not-dead (Đỏ không có nghĩa là chết)
Thuốc nhuộm đỏ nói rằng màng tế bào đã để nó lọt qua. Sau khi bị nóng hay bị một căng thẳng mạnh khác, màng của tế bào nấm men có thể rò một thời gian rồi kín lại. Hazel Davey và P. Hexley nhuộm tế bào nấm men ngay sau căng thẳng như thế, và nhuộm lần nữa sau đó ít lâu. Khoảng 7 phần trăm số tế bào đã khép màng lại trong khoảng giữa hai lần [@davey2011]. Vậy "đỏ" là cái đã được đo. "Chết" là một lời khẳng định, và nó cần một phép thử thứ hai, chẳng hạn xem tế bào còn phân chia được không.
:::

## Một vạch được vẽ trước khi nhìn

Màu xanh bắt đầu từ đâu? Trong biểu đồ thứ ba có một khoảng trống, và vạch đi qua khoảng trống ấy. Ophelia Venturelli và cộng sự đã làm thế với nấm men nuôi bằng hai loại đường: vạch của họ nằm gần điểm thấp nhất giữa hai đỉnh [@venturelli2015]. Nhưng nhiều khi không có khoảng trống. Các tế bào tối có sẵn một ít ánh sáng của mình, *ánh sáng riêng*, và những tế bào xanh yếu bắt đầu ngay nơi ánh sáng riêng kết thúc. Bây giờ thì ai vẽ vạch, và vẽ khi nào, trở nên quan trọng.

Hãy lấy vạch từ những tế bào không thể xanh. Ghi nó lại, rồi mới mở tệp của mẫu. Trong @fig:f7-15-line-from-control, các tế bào không có gene của protein phát sáng là một [[control-group|nhóm đối chứng]] như thế. Chúng phải thuộc cùng một chủng, được nuôi như nhau, và được đo trong cùng một ngày với cùng cách chỉnh các đầu dò.

::: figure fig:f7-15-line-from-control {fig=f7-15-line-from-control width=1 alt="Hai biểu đồ tần số của ánh sáng xanh, cái này nằm trên cái kia. Ở trên là đối chứng không có gene GFP, một đỉnh ở 10. Ở dưới là mẫu, một đỉnh cao ở 10 với một bờ vai rộng về bên phải. Vạch liền ở 32 để lại bên phải nó 1 phần trăm của đối chứng và 30 phần trăm của mẫu. Vạch đứt ở 22 để lại 5 phần trăm và 39 phần trăm."}
Vạch lấy từ đối chứng. Vạch liền để lại 1 phần trăm của đối chứng ở bên phải nó. Vạch đứt là một lời đoán bằng mắt trên mẫu. Số liệu tự đặt, mỗi biểu đồ có 2 000 tế bào.
:::

::: example ex:f7-15-line-from-control (Cái giá của vạch)
Đối chứng và mẫu mỗi bên có 2 000 tế bào. Ta đặt vạch ở chỗ còn 20 tế bào của đối chứng nằm bên phải nó, tức một phần trăm. Trong mẫu có 591 tế bào nằm bên phải vạch:
$$ \frac{591}{2000} = 0.30. $$
Một vạch bằng mắt, đặt ở chân đỉnh, cho 787 tế bào, tức 39 phần trăm. Trong chương trình tạo ra các số này, 40 phần trăm số tế bào có gene được bật, dù nhiều tế bào chỉ bật yếu.

Vậy là con mắt đến gần hơn ư? Ở đây thì có, nhờ may mắn. Đối chứng nói rằng 5 phần trăm số tế bào tối cũng nằm quá vạch ấy, và không có đối chứng thì chẳng ai biết. Vạch chặt bỏ sót những tế bào xanh yếu, và nó cho bạn biết nó để lọt bao nhiêu tế bào tối. "30 phần trăm của mẫu và 1 phần trăm của đối chứng nằm quá vạch" là một câu mà bạn dùng được.
:::

Vạch ở một phần trăm là một thói quen chứ không phải định luật. Nếu cứ một nghìn tế bào mới có một tế bào xanh, thì một phần trăm tế bào xanh giả sẽ vùi lấp chúng.

Khi có nhiều hơn một thuốc nhuộm thì cần thêm một loại đối chứng: với mỗi màu, những tế bào chỉ có màu ấy và không có màu nào khác. @sec:colours-that-spill-over cho thấy chúng dùng để làm gì. Một bài hướng dẫn của Holden Maecker và Joseph Trotter xếp các đối chứng theo việc mà mỗi loại làm được [@maecker2006].

## Thử với năm người đọc

Bạn không cần laser để thấy một vạch vẽ bằng mắt phụ thuộc vào con mắt đến đâu. Năm người và @fig:f7-15-lab-dots là đủ.

::: figure fig:f7-15-lab-dots {fig=f7-15-lab-dots width=1 alt="Hai biểu đồ chấm, ánh sáng xanh theo ánh sáng trước, không có vạch nào. Bên trái là đối chứng có 45 chấm, vài chấm ở góc dưới bên trái và một đám mây ở nửa dưới. Bên phải là mẫu có 90 chấm, vài chấm ở góc, một đám mây ở nửa dưới và một đám thưa ở trên, lan vào đám thứ nhất."}
Hai biểu đồ cho bài thực hành, không có vạch. Đối chứng gồm các tế bào không có gene của protein phát sáng. Các chấm ở góc là bụi. Số liệu tự đặt.
:::

::: lab lab:f7-15-five-readers (Năm người đọc, một biểu đồ) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=5 people=others control="biểu đồ của các tế bào không có gene, được đọc với cùng một vạch"}
*Câu hỏi.* Năm người có khớp nhau hơn về một tỉ lệ khi một đối chứng cho họ biết đặt vạch ở đâu không?

*Dự đoán của bạn.* Hãy ghi tỉ lệ nhỏ nhất và lớn nhất mà bạn chờ đợi từ năm người, trước hết là khi đọc bằng mắt, sau đó là khi có đối chứng.

::: safety
Mỗi người đọc phải đồng ý cho bạn dùng câu trả lời của họ. Ghi một chữ cái cho mỗi người và không ghi tên. Không ai bị kiểm tra: một vạch bằng mắt không có chỗ nào là chỗ đúng.
:::

*Bạn cần.* Năm người đọc, mỗi người hai bản sao của @fig:f7-15-lab-dots, hoặc những tờ giấy mỏng để đặt lên trang sách, một cái thước và một cây bút chì.

*Các bước.*

1. Che đối chứng lại. Mỗi người đọc làm một mình, không nhìn người khác.
2. Nhờ người đọc bỏ qua bụi ở góc và vẽ một vạch nằm ngang ở chỗ màu xanh bắt đầu. Đếm số chấm trên vạch và tổng số chấm ngoài góc bụi. Thương của hai số là tỉ lệ thứ nhất.
3. Lấy bản sao mới và mở đối chứng ra. Bây giờ đưa một quy tắc: đặt vạch ở chỗ còn hai chấm của đối chứng nằm trên nó.
4. Mang vạch sang mẫu ở cùng độ cao, rồi đếm lại. Đây là tỉ lệ thứ hai.

*Từ mười lần đếm đến một câu trả lời.* Với mỗi cách, viết năm tỉ lệ thành một hàng rồi lấy số lớn nhất trừ số nhỏ nhất. So sánh hai khoảng.

*Điều gì có thể sai.* Mọi người đều đọc biểu đồ bằng mắt trước, nên sự quen tay có thể giúp cách thứ hai. Hãy cho vài người bắt đầu với đối chứng. Một chấm nằm đúng trên vạch có thể đếm theo hai cách, vì vậy hãy thống nhất một quy tắc trước khi bắt đầu.
:::

Chưa ai làm bài thực hành này với hình của chúng tôi, nên các câu trả lời trong phần bài tập là tự đặt và có ghi rõ như thế.

## Hỏi gì ở một hình có cổng

Hãy tìm bốn điều. Có hình vẽ các cổng, theo đúng thứ tự, với số đếm hay tỉ lệ bên cạnh mỗi cổng không? Đối chứng có được vẽ với cùng một vạch không? Cuối cùng còn lại bao nhiêu sự kiện? Và vạch có được định trước khi nhìn mẫu không, như trong một [[preregistration|kế hoạch viết trước]]? Một bài báo năm 2008 liệt kê những gì tác giả phải cho biết về mẫu, máy và cổng [@lee2008]. Có những chương trình tự tìm ra các đám mây mà không cần ngón tay. Chúng bỏ đi bàn tay chứ không bỏ đi sự lựa chọn, vì chương trình nào cũng có những thông số phải chỉnh [@oneill2013].

::: check chk:f7-15-which-gate
Trong @fig:f7-15-three-gates, nếu không có cổng nào thì tỉ lệ tế bào xanh là bao nhiêu? Trong cả 10 000 sự kiện có 3 850 sự kiện nằm bên phải vạch xanh. Vì sao con số này gần 40 phần trăm mà vẫn không phải là câu trả lời tốt?
:::
