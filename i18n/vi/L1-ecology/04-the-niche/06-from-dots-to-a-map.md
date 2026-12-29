---
title: Từ các chấm đến bản đồ
source: content/L1-ecology/04-the-niche/06-from-dots-to-a-map.md
source_hash: "20bc2cd0"
translator: agent:l1-ch04
reviewed_by: ""
---

Một ngăn kéo trong bảo tàng có một con ếch trong lọ. Trên nhãn ghi một cái tên, một ngày và một nơi. Một cơ sở dữ liệu chứa hàng nghìn dòng như thế, từ những ngăn kéo khác và những năm khác. Chúng có cho bạn biết nên tìm loài ếch này ở chỗ nào khác trên đảo không? Chúng cho bạn một phỏng đoán đầu tiên, nhờ một chuyến đi qua hai không gian của @sec:a-space-with-many-axes.

## Một hòn đảo nhỏ, làm bằng tay

Trong ví dụ này, với các con số tự đặt ra, một hòn đảo có mười hai ô vuông, và bạn biết khí hậu của mỗi ô. Một loài ếch đã được ghi nhận ở bốn ô.

| Ô | Tháng lạnh nhất (°C) | Mưa trong năm (mm) | Có ghi nhận ếch? |
| --- | --- | --- | --- |
| A | 18 | 2 600 | có |
| B | 14 | 2 800 | |
| C | 16 | 1 800 | có |
| D | 20 | 1 100 | |
| E | 20 | 2 400 | có |
| F | 11 | 3 000 | |
| G | 13 | 1 900 | |
| H | 21 | 900 | |
| I | 22 | 2 000 | có |
| J | 19 | 2 200 | |
| K | 20 | 1 500 | |
| L | 23 | 1 000 | |

Trong bốn ô có ếch, tháng lạnh nhất đi từ 16 đến 22 °C, và lượng mưa từ 1 800 đến 2 600 mm. Hãy xét lần lượt tám ô còn lại. Ô nào nằm trong cả hai khoảng? Bạn phải tìm thấy một ô, ô J. Nó đáng để đi một chuyến dưới mưa với cây đèn. @fig:l1-04-dots-to-map cho thấy cùng những bước ấy bằng hình.

::: mechanism mech:l1-04-envelope (Các bản ghi trở thành bản đồ khí hậu thích hợp như thế nào)
1. Bản ghi. Đánh dấu mỗi nơi mà loài đã được thấy và được gọi tên. Không có dấu chỉ có nghĩa là không có bản ghi.
2. Tra cứu. Đọc khí hậu của mỗi nơi đã đánh dấu từ một bản đồ khí hậu. Mỗi chấm trên bản đồ trở thành một điểm trong không gian các điều kiện.
3. Vẽ một hình. Kẻ một đường quanh các điểm. Đường đơn giản nhất là một cái hộp từ giá trị thấp nhất đến cao nhất trên mỗi trục.
4. Quay lại. Tô mỗi nơi trên bản đồ mà khí hậu nằm trong hình. Một số nơi được tô không có bản ghi nào.

::: figure fig:l1-04-dots-to-map {fig=l1-04-dots-to-map width=1 alt="Bốn khung. Khung a, bản ghi: một hòn đảo gồm mười hai ô vuông xếp ba hàng, mỗi hàng bốn ô, có chấm ở các ô A, C, E và I. Khung b, khí hậu tại các chấm: một đồ thị có tháng lạnh nhất và lượng mưa làm trục và bốn điểm tô đặc. Khung c, một cái hộp: cùng đồ thị ấy với một hộp đứt nét quanh bốn điểm và tám điểm rỗng cho các ô khác; một trong số đó, J, nằm trong hộp. Khung d, trở lại bản đồ: các ô A, C, E, I và J được tô màu, và J mang một dấu hỏi."}
Bốn bước từ các chấm đến bản đồ, cho một loài ếch tự đặt ra trên một hòn đảo tự đặt ra. Khí hậu của ô J nằm trong hộp, dù ô này không có bản ghi.
:::
:::

Chương trình máy tính đầu tiên thuộc loại này, BIOCLIM, ra đời năm 1984 [@booth2014]. Các chương trình mới hơn dùng những hình tốt hơn cái hộp và để các trục tác động cùng nhau. Chúng được gọi là [[species-distribution-model>|mô hình phân bố loài]], và Tập L8 xây dựng chúng. Bốn bước thì vẫn như cũ.

::: model mod:l1-04-envelope (Hộp khí hậu) {lean="none: a rule for drawing a map from records, with assumptions that only data can test"}
*Quy tắc.* Với mỗi trục, lấy giá trị thấp nhất và cao nhất ở những nơi có bản ghi. Một nơi được coi là thích hợp khi nó nằm giữa hai giá trị này trên mọi trục.

*Giả định.* Các bản ghi đều đúng. Chúng đến từ mọi kiểu nơi mà loài sống. Các trục đã chọn là những trục quan trọng. Loài đã đến được mọi nơi hợp với nó.

*Chỗ nó sai.* Cái hộp cho thấy một phần của ổ sinh thái thực tế, trong phạm vi mà các bản ghi cho thấy. Nó có góc vuông, đúng chỗ mà @sec:a-space-with-many-axes tìm thấy sai sót. Một bản ghi sai có thể kéo giãn nó.
:::

::: example ex:l1-04-one-record (Một bản ghi nặng đến đâu?)
Giả sử nhãn của con ếch ở I bị đọc nhầm thành L, với 23 °C và 1 000 mm. Với A, C, E và L, cái hộp đi từ 16 đến 23 °C và từ 1 000 đến 2 600 mm. Giờ thì D, I, J và K cũng nằm trong. Một cái nhãn sai đã đưa bản đồ từ năm ô lên tám ô.

*Giới hạn để kiểm tra.* Với một bản ghi duy nhất, cái hộp không có bề rộng, và chỉ những ô có đúng khí hậu ấy được tô.
:::

## Có thể thử một bản đồ không?

Bản đồ những nơi thích hợp là một phỏng đoán, và một phỏng đoán phải có thể sai. Phép thử tốt nhất là đi đến cả những nơi được tô lẫn những nơi để trắng, và xem loài có xuất hiện thường hơn ở nơi được tô không. Một phép thử khác dùng thời gian. Nếu khí hậu dời chỗ, một loài đi theo ổ sinh thái của nó cũng phải dời theo.

Từ năm 1911 đến năm 1929, Joseph Grinnell và cộng sự ghi lại các loài chim ở nhiều điểm trong dãy núi Sierra Nevada. Từ năm 2003 đến năm 2008, những nhóm khác trở lại 82 điểm trong số đó [@tingley2009].

::: evidence ev:l1-04-birds-move (Chim có đi theo ổ sinh thái của chúng khi khí hậu thay đổi không?)
*Câu hỏi.* Khí hậu của các điểm đã thay đổi giữa hai cuộc khảo sát. Trung bình chúng ấm lên 0,8 °C. Chim có đổi chỗ theo hướng của khí hậu mà trước đó chúng đã sống không?

*Phương pháp.* Morgan Tingley và cộng sự xét 53 loài [@tingley2009]. Với mỗi loài, họ hỏi liệu những điểm nó đã giành thêm và đã mất có đưa nó lại gần tâm của ổ sinh thái của nó không, một lần cho nhiệt độ và một lần cho mưa và tuyết.

*Quan sát.* Không có đối chứng. So sánh là giữa hai thời điểm ở cùng những điểm ấy. Các tác giả đã hiệu chỉnh cho những con chim có mặt mà bị bỏ sót.

*Kết quả.* Trong 53 loài, 13 loài chỉ theo nhiệt độ, 21 loài chỉ theo mưa và tuyết, 14 loài theo cả hai và 5 loài không theo cái nào. Vậy 48 trong 53 loài theo ít nhất một trong hai. Một trong năm loài không theo cái nào là chim nhại đất California, dù nó chỉ được tìm thấy ở ít điểm.

*Loại trừ.* Khó dung hoà kết quả này với ý cho rằng những loài chim này ở yên tại chỗ dù khí hậu làm gì đi nữa.

*Còn bỏ ngỏ.* Hai trục cho mỗi loài hai cơ hội để khớp. Thức ăn, lửa và rừng cũng thay đổi trong cùng thế kỉ ấy.
:::

48 trong 53 có nhiều không? Hãy hỏi tung đồng xu sẽ cho gì. Một loài chim dời chỗ ngẫu nhiên đi đúng hướng trong một nửa số trường hợp. Nó trượt cả hai trục với xác suất $0.5 \times 0.5 = 0.25$. Vậy nhờ may rủi, khoảng 40 trong 53 loài sẽ theo ít nhất một trục. 48 lớn hơn 40, nhưng kém ấn tượng hơn vẻ ngoài của con số "91 phần trăm". Phép đếm này là của chúng tôi, không phải của bài báo. Hãy giữ lấy một thói quen từ đây: trước khi khen một tỉ lệ, hãy tính tỉ lệ mà may rủi sẽ cho.

Những bản đồ như thế cũng được dùng để đoán các loài có thể sống ở đâu sau năm mươi năm nữa. Đây là cách dùng khó nhất, vì một số khí hậu sắp tới chưa tồn tại ở nơi nào hôm nay. Việc vùng phân bố dời chỗ, gọi là [[range-shift>|dịch chuyển vùng phân bố]], sẽ trở lại ở Chương 17, Con người trong lưới sống.

::: check chk:l1-04-j-is-empty
Bạn đến ô J năm lần vào ban đêm mà không thấy con ếch nào. Hãy nêu bốn lí do khác nhau. Lí do nào bạn có thể làm cho ít khả năng hơn bằng cách đi thêm lần nữa?
:::
