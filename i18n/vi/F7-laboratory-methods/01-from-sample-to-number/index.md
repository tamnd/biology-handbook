---
title: Từ mẫu đến con số
source: content/F7-laboratory-methods/01-from-sample-to-number/index.md
source_hash: "0a50c2ad"
translator: agent:f7-ch01
reviewed_by: ""
---

::: figure fig:f7-01-opening-plate {fig=f7-01-opening-plate width=1 alt="Một đồ thị có hai chấm mang thanh sai số, ở mức 1 cho 25 độ và ở mức 3 cho 37 độ. Các mũi tên dẫn từ đồ thị đến một tấm màng nhạt màu có hai hàng vạch, một bản gel, một ống nhỏ và một tế bào nấm men. Bên các mũi tên có bốn câu hỏi: độ xám có đúng là lượng không, tất cả đã sang hết chưa, các làn có được nạp như nhau không, mọi tế bào đã mở chưa."}
Từ đồ thị đi ngược về tế bào. Ở mỗi mũi tên có một nỗi ngờ mà đồ thị không cho thấy. Ví dụ với số đặt ra.
:::

Trên tường một hành lang còn treo một tấm áp phích mà ai đó quên gỡ. Trên đó là một đồ thị có hai chấm. Chấm bên trái nằm ở mức 1, chấm bên phải ở mức 3, và mỗi chấm có một thanh mảnh xuyên qua. Dòng tiêu đề viết: protein X tăng sau khi ấm lên. Một người cầm tách cà phê đọc nó trong bốn giây, gật đầu rồi đi tiếp.

Hãy nán lại một chút. Sau hai chấm ấy là một bảng có mười hai con số. Sau cái bảng là bức ảnh chụp một tấm màng nhạt màu có những vạch xám. Các vạch đến từ một miếng thạch, miếng thạch được nạp từ sáu ống nhỏ, và các ống được rót từ những bình canh nuôi ấm và đục. Bơi trong canh là nấm men, thứ nấm men làm nở bánh mì.

Trên cả con đường ấy không ai nhìn thấy một phân tử protein X nào. Người ta thấy canh nuôi, thấy một giọt trong, rồi cuối cùng là một vệt xám. Một cái máy đổi vệt xám ấy thành con số. **Một con số đi ra khỏi tế bào bằng cách nào, và chuyện gì có thể xảy ra với nó trên đường?**

Bạn sẽ đi con đường này hai lần. Lần đầu đi ngược, từ đồ thị về tế bào, và ở mỗi bước nhặt lên một nỗi ngờ. Lần sau đi xuôi, và hỏi cái gì mất, cái gì run, cái gì lệch. Cuối cùng bạn vẽ một đường thẳng nhờ các mẫu đã biết, và nó đổi một vệt xám thành một lượng. Các con số sau hai chấm là số đặt ra, và chúng sẽ đi cùng bạn suốt tập này. Nấm men, protein và các phương pháp thì có thật.

## Mục tiêu

Sau chương này bạn có thể:

- nói về một đồ thị đã công bố: cái gì đã được đo, một chấm thay cho cái gì và thanh của nó cho biết điều gì;
- đi ngược từ con số về tế bào và ở mỗi bước nêu một điều có thể đi sai;
- tính xem nhiều bước để lại bao nhiêu, và nói khi nào một mất mát làm hỏng phép so sánh;
- phân biệt ba lần đọc một ống với ba mẻ cấy, trong một đồ thị và trong một bảng;
- tách nhiễu khỏi một thiên lệch đều đặn, và nói mỗi thứ cần gì;
- đọc ngược một mẫu chưa biết từ đường của các mẫu đã biết kèm theo khoảng của nó, và nói vì sao một giá trị nằm ngoài các mẫu ấy chỉ là phỏng đoán;
- tìm giới hạn phát hiện từ các mẫu trắng.

## Bạn đã sẵn sàng chưa?

Các đáp án nằm ở đầu phần lời giải. Nếu một câu trả lời chưa đến, hãy đọc lại chỗ được nêu tên.

::: check chk:f7-01-ready
1. Đơn vị thí nghiệm là gì? (Tập F4, Chương 4, Đơn vị.)
2. Ba giá trị là 0,8, 1,0 và 1,2. Trung bình của chúng là bao nhiêu, và độ lệch chuẩn là bao nhiêu? (Tập F4, Chương 7, Biến thiên là tin tức.)
3. Độ lệch chuẩn và sai số chuẩn khác nhau ở chỗ nào? (Tập F4, Chương 8, Bạn chắc đến đâu.)
4. Một đường thẳng có độ dốc 5 và cắt trục đứng ở 4. Giá trị nào ứng với $x = 20$? (Tập F4, Chương 14, Đường thẳng.)
5. Một bản gel có SDS cho một vạch gần đỉnh và một vạch gần đáy. Vạch nào chứa các chuỗi dài hơn? (Tập M1, Chương 3, Đọc một trình tự.)
:::

## Bản đồ của chương

@fig:f7-01-chapter-map cho thấy đường đi. Mục 1 và 2 *đi ngược* từ đồ thị về tế bào, rồi đi xuôi một lần. Các mục từ 3 đến 5 hỏi chuyện gì xảy ra với lượng chất trên đường: một phần *mất*, một phần *run*, một phần *lệch*. Mục 6 *buộc chặt con số* bằng các mẫu đã biết.

::: figure fig:f7-01-chapter-map {fig=f7-01-chapter-map width=1 alt="Một bản đồ có sáu ô đánh số trong ba hàng. Đi ngược: 1 hai chấm, 2 về lại tế bào. Ngờ vực: 3 cái gì mất, với các cột thấp dần, 4 cái gì là một, với ba bình, và 5 nhiễu và thiên lệch, với hai tấm bia. Buộc chặt: 6 các mẫu đã biết, với năm điểm trên một đường thẳng. Các mũi tên dẫn từ hàng này xuống hàng kia."}
Đường đi qua chương. Các con số là số mục. Các mũi tên cho thấy bạn cần gì trước khi đi tiếp.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một mẫu đi qua ba bước, và mỗi bước giữ lại 80 phần trăm protein. Bao nhiêu đến được cuối đường: khoảng 80, khoảng 70 hay khoảng 50 phần trăm?
2. Hai người so sánh nấm men ấm với nấm men mát. Người thứ nhất nuôi mỗi loại một bình và đọc mỗi bình chín lần. Người thứ hai nuôi mỗi loại ba bình và đọc mỗi bình một lần. Bạn tin kết quả của ai hơn?
3. Một cái cân chỉ 10,30 gam cho một quả cân 10 gam. Bạn cân một trăm lần rồi lấy trung bình. Trung bình sẽ đến gần 10 cỡ nào?

@sec:what-is-lost-on-the-way trả lời câu thứ nhất, @sec:three-tubes-are-not-three-cultures câu thứ hai, và @sec:noise-and-lean câu thứ ba.
