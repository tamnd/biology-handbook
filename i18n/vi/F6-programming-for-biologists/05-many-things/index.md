---
title: Nhiều thứ cùng lúc
source: content/F6-programming-for-biologists/05-many-things/index.md
source_hash: "b974c899"
translator: agent:f6-ch05
reviewed_by: ""
---

::: figure fig:f6-05-opening-plate {fig=f6-05-opening-plate width=1 alt="Bãi cỏ thoáng với vài cây dương rung mảnh phía sau. Bốn ô vuông bằng dây nằm cạnh nhau trên mặt đất, trong đó mọc những cây thấp có nhiều hình dáng. Một tờ giấy trên bìa kẹp có hai cột diện tích và số loài, với các hàng 1 và 4,375, 2 và 5,817, 4 và 7,600, 240 và 27."}
Những ô vuông bằng dây trên khoảng đất trống giữa các cây dương rung. Trên tờ giấy là bốn hàng của một bảng số năm 1922: diện tích tính bằng m², và số loài cây trung bình mọc trên đó.
:::

Một nhà sinh thái học thực vật quỳ xuống giữa bãi đất trống, quanh là những cây dương rung của miền bắc Michigan. Trước mặt là một ô vuông, mỗi cạnh \qty{1}{m}. Nhà sinh thái học ghi lại mỗi loại cây mọc trong ô. Rồi mọi thứ lặp lại ở ô kế tiếp, 240 lần.

Người ấy là Henry Allan Gleason, và @fig:f6-05-opening-plate vẽ những ô vuông như thế. Một bài báo năm 1922 cho biết kết quả [@gleason1922]. Trung bình một ô có 4,375 loài, và cả 240 ô gộp lại có 27 loài. Vậy là những cái tên cũ cứ gặp lại mãi: 240 lần 4,375 là 1 050 dòng trong sổ, cho 27 loại cây.

Làm sao giữ được nhiều thứ đến vậy? Chương trình ở các chương trước cho mỗi giá trị một ô có tên riêng. Với 1 050 dòng ghi, bạn sẽ cần 1 050 cái tên, và chương trình sẽ dài hơn cả cuốn sổ.

Bạn cần những cách để đặt nhiều giá trị dưới một cái tên. Chương này có ba cách: một hàng ô, một tấm thẻ ghi tên và số đếm, và một chiếc hộp có nhiều ngăn cho một con vật. Nhờ chúng, chương trình của bạn giữ được một buổi sáng đầy chim, một bảng chim cánh cụt, và cuối cùng là các ô vuông của Gleason. Rồi nó trả lời một câu hỏi mà không ai trả lời được bằng cách đếm. Nếu \qty{240}{m^2} có 27 loại cây, thì cả vùng đất \qty{25}{km^2} ấy có bao nhiêu loại? Chương trình sẽ trả lời ngay lập tức. Bạn có tin nó không?

## Mục tiêu

Học xong chương này, bạn có thể:

- giữ một danh sách giá trị trong một *slice*, nối thêm vào nó, đi dọc theo nó, và nói các ô của nó mang số nào;
- đoán trước khi nào hai cái tên dùng chung một hàng ô, và tạo một bản sao khi cần;
- đếm từng loại bằng một *map*, và phân biệt "không tìm thấy" với "chưa bao giờ tìm";
- mô tả một con vật bằng một *struct*, và một bảng các con vật bằng một slice gồm các struct;
- vẽ một đường thẳng qua các logarit, và nói tới đâu thì nó thôi dẫn đường.

## Bạn đã sẵn sàng chưa?

Đáp án nằm ở đầu phần lời giải.

::: check chk:f6-05-ready
1. Một chuỗi chữ có 6 chữ cái. Trong Go, chữ cái cuối mang số mấy? (Chương 3, Rẽ nhánh và vòng lặp.)
2. Một hàm nhận số 5 vào ô `n` của nó rồi đổi `n` thành 6. Bên gọi đã đưa cho nó biến `count`, đang giữ số 5. Sau đó `count` giữ số mấy? (Chương 4, Hàm.)
3. Một hàm trả về một lỗi khác `nil` thì điều đó nghĩa là gì? (Chương 4, Hàm.)
4. Đường thẳng bình phương tối thiểu qua một đám điểm làm cho đại lượng nào nhỏ nhất có thể? (Tập F4, Chương 14.)
:::

## Bản đồ của chương

@fig:f6-05-chapter-map cho thấy sáu trạm dừng, từ một hàng ô đến các ô vuông bằng dây.

::: figure fig:f6-05-chapter-map {fig=f6-05-chapter-map width=1 alt="Một con đường uốn lượn với sáu trạm có đánh số. Một, một con chim sẻ đứng trên hàng ba ô. Hai, hai chiếc hộp nhỏ cùng chỉ vào một hàng ô. Ba, một tấm thẻ đếm. Bốn, một con chim cánh cụt bên chiếc hộp có ba ngăn. Năm, ba chiếc hộp như thế xếp thành cột. Sáu, ba ô vuông lồng nhau có cây mọc."}
Trạm 1 là @sec:a-list-of-species-in-a-slice, trạm 2 là @sec:two-slices-one-row-of-boxes, cứ thế cho tới @sec:species-and-area-by-program. Ba trạm đầu giữ nhiều giá trị cùng một kiểu, hai trạm sau giữ nhiều điều về nhiều con vật, và trạm cuối đem tất cả ra ngoài trời.
:::

## Dự đoán

Hãy viết câu trả lời của bạn ra giấy.

1. Bạn có một danh sách khối lượng mang tên `raw`. Bạn viết `clean := raw` rồi sửa một khối lượng sai trong `clean`. Bây giờ `raw` giữ gì?
2. Một bảng đếm chim có bốn con chim sẻ và hai con cu gáy. Bạn hỏi chương trình số đếm của cò ngàng lớn, loài chim chưa ai gõ vào. Nó dừng lại với một thông báo, hay đưa ra một con số?
3. Hãy đoán số loại cây trên \qty{25}{km^2} của vùng đất dương rung.

Câu trả lời nằm ở @sec:two-slices-one-row-of-boxes, @sec:a-map-from-name-to-count và @sec:species-and-area-by-program.
