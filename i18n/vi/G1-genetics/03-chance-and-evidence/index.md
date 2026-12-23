---
title: Cơ hội và bằng chứng
source: content/G1-genetics/03-chance-and-evidence/index.md
source_hash: 46fc1d8c
translator: agent:g1-c1-03
reviewed_by: ""
---

::: figure fig:g1-03-opening-plate {fig=g1-03-opening-plate width=1 alt="Hai cột cao cho số đếm 7,324 hạt đậu của Mendel. Cột bên trái, hạt trơn, lên tới 5,474; cột bên phải, hạt nhăn, lên tới 1,850. Một đường nét đứt mờ được vẽ ngang mỗi cột ở độ cao mà một sự chia tách ba trên một thật gọn sẽ cho: 5,493 cho hạt trơn và 1,831 cho hạt nhăn. Các cột quan sát được nằm hơi thấp hơn và hơi cao hơn các đường nét đứt, gần nhưng không khớp đúng. Một nhãn bên phải ghi quan sát 5,474 trên 1,850, một tỉ lệ 2,96 trên 1. Bên dưới, một ghi chú ngắn: số đếm gần ba trên một, nhưng không nằm đúng trên nó."}
Năm 1866 Gregor Mendel báo cáo 7,324 hạt từ những cây đậu lai tự thụ phấn: 5,474 hạt trơn và 1,850 hạt nhăn [@mendel1866]. Một sự chia tách ba trên một thật gọn sẽ cho 5,493 và 1,831. Số đếm thì gần, nhưng nó không đúng bằng ba trên một. Không số đếm thực nào từng như vậy.
:::

Năm 1866 Gregor Mendel công bố một số đếm mà đến nay vẫn dạy mỗi nhà di truyền học nghề của họ. Ông đã lai những cây đậu làm ra hạt trơn với những cây làm ra hạt nhăn, rồi để đời con lai tự thụ phấn. Sau đó ông đếm những hạt chúng mang: 5,474 hạt trơn và 1,850 hạt nhăn, một tỉ lệ 2,96 trên 1 [@mendel1866]. Ông đọc nó là ba trên một, và Chương 2 cho thấy vì sao một phép lai kiểu này cho ra gần con số đó. Nhưng số đếm không nằm đúng chóc trên ba trên một. Nó không thể. Một số nguyên hạt hiếm khi chia được thành những phần ba và phần tư chính xác, và cơ hội dịch mỗi số đếm đi một chút.

Đây là bài toán của cả chương. Một lí thuyết tiên đoán một tỉ lệ. Một số đếm không bao giờ nằm đúng trên nó. Vậy nên một người trồng có thể báo cáo 85 hạt trơn và 15 hạt nhăn, chứ không phải 75 và 25 mà ba trên một tiên đoán. Khi ấy bạn phải quyết định. Khoảng chênh đó có phải là sự rung lắc thông thường của cơ hội, nên lí thuyết ba trên một vẫn đứng vững? Hay nó quá lớn để đổ cho cơ hội, nên lí thuyết sai? Bạn không thể trả lời bằng mắt. Bạn cần một quy tắc biến một số đếm và một tỉ lệ thành một con số duy nhất, và một con số cho bạn biết khi nào khoảng chênh là quá lớn.

Những công cụ làm điều này là các công cụ của xác suất. Bạn sẽ gặp chúng theo thứ tự mà một nhà di truyền học cần đến. Trước hết, hai quy tắc cho cơ hội của một kết cục trong một phép lai. Rồi một cách biến một tỉ lệ thành những con số bạn mong đợi đếm được. Rồi một quy luật cho việc một số đếm trong gia đình nhỏ sẽ nhảy nhót nhiều đến đâu. Cuối cùng, một phép kiểm định cân một số đếm trọn vẹn với một tỉ lệ và báo cáo xem nó có hợp không. Ở cuối bạn sẽ quay phép kiểm định sang chính những con số của Mendel, và gặp một khẳng định nổi tiếng mà đến nay vẫn chưa ngã ngũ: rằng các số đếm của Mendel hợp với tỉ lệ của chúng khéo đến mức không thể là công của cơ hội.

## Mục tiêu

Sau chương này bạn có thể:

- dùng quy tắc nhân và quy tắc cộng để tìm cơ hội của một kết cục trong một phép lai;
- biến một tỉ lệ và một tổng số thành những con số bạn mong đợi đếm được;
- dùng phân phối nhị thức để tìm cơ hội của một số đếm cho trước trong một gia đình có kích thước cố định;
- phát biểu một giả thuyết không cho một phép lai, và tính một con số chi bình phương để cân một số đếm với một tỉ lệ;
- tìm bậc tự do, so sánh chi bình phương với một giá trị tới hạn, và nói bằng lời giản dị kết quả cho thấy và không cho thấy điều gì;
- giải thích lập luận năm 1936 của Fisher rằng các số đếm của Mendel hợp quá khéo, và nói vì sao vấn đề vẫn còn đang tranh cãi.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các lời giải nằm ở đầu phần lời giải.

::: check chk:g1-03-ready
1. Xác suất của một biến cố là gì, và những giá trị lớn nhất và nhỏ nhất mà một xác suất có thể nhận là bao nhiêu? (Toán 3.0, Tập S21.)
2. Một cây đậu lai đơn lẻ được tự thụ phấn. Chương 2 cho thấy hạt của nó đến gần ba hạt trơn cho mỗi một hạt nhăn. Tỉ lệ ba trên một này đến từ đâu? (Chương 2.)
3. Khi các tế bào sinh dục hình thành, mỗi tế bào mang một thành viên của mỗi cặp nhân tố, chọn ngẫu nhiên. Lần phân bào nào làm điều này, và bạn đã gặp nó ở tập nào? (Tập C1, và Tập S13.)
4. Một phép lai được mong đợi cho đời con theo tỉ lệ 9 : 3 : 3 : 1. Mỗi phần đứng cho phân số nào của đời con, và bốn phân số có cộng lại thành một không? (Toán nhà trường.)
5. Bạn tung một đồng xu công bằng hai lần. Cơ hội của hai mặt ngửa là bao nhiêu, và vì sao bạn nhân chứ không cộng? (Toán 3.0, Tập S21.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:g1-03-chapter-map. Nó theo đuổi một câu hỏi: khi nào một số đếm hợp với một tỉ lệ? Bạn xây dựng xác suất của một kết cục đơn lẻ, rồi những con số mà một tỉ lệ tiên đoán, rồi độ trải của một số đếm nhỏ, và chỉ khi đó mới đến phép kiểm định quyết định. Hai chặng cuối lùi lại khỏi phép kiểm định và hỏi nó có thể được tin cậy để cho thấy điều gì.

::: figure fig:g1-03-chapter-map {fig=g1-03-chapter-map width=0.9 alt="Một lối đi với bảy chặng, từ trái sang phải, mỗi chặng có một hình nhỏ. Hai quy tắc của cơ hội: hai nhánh nối lại, một được nhân và một được cộng. Số lượng kì vọng: một tỉ lệ ba trên một biến thành một số đếm. Đếm một gia đình: một hàng bốn hạt, một số được tô đầy. Khi nào một số đếm hợp: một cái cân cân một số đếm với một tỉ lệ. Bậc tự do và một giá trị tới hạn: một đường cong với một vạch cắt qua đuôi nó. Khẳng định của Fisher: một sự khớp gần đến mức trông đáng ngờ. Chặng cuối đứng riêng ra và hỏi phép kiểm định cho thấy điều gì."}
Bảy chặng. Ba chặng đầu xây dựng xác suất mà một phép lai cần. Chặng thứ tư và thứ năm chính là phép kiểm định chi bình phương. Chặng thứ sáu quay phép kiểm định sang dữ liệu của Mendel, và chặng cuối cân nhắc một phép kiểm định độ khớp có thể khẳng định điều gì một cách trung thực.
:::

## Hãy tiên đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại. Một phỏng đoán sai thì có ích: bạn sẽ biết đúng lúc mình thay đổi suy nghĩ.

1. Một phép lai ba trên một cho 100 đời con. Cơ hội tiên đoán khoảng 75 thuộc một loại và 25 thuộc loại kia. Một người trồng đếm được 85 và 15. Khoảng chênh đó có đủ nhỏ để đổ cho cơ hội, nên lí thuyết ba trên một vẫn đứng vững, hay đủ lớn để nghi ngờ nó? Hãy viết có hoặc không, kèm một lí do.
2. Giả sử Mendel đã lặp lại một trong các số đếm của ông một trăm lần. Qua một trăm số đếm đó, các kết quả trung bình nên đến gần đúng ba trên một đến mức nào? Có khả năng nào một tập số đếm đến quá gần tỉ lệ không?

@sec:when-does-a-count-fit trả lời câu hỏi thứ nhất, và @sec:fishers-claim trả lời câu hỏi thứ hai.
