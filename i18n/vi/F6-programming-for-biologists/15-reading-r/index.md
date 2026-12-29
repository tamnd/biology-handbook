---
title: Đọc R
source: content/F6-programming-for-biologists/15-reading-r/index.md
source_hash: "76be0373"
translator: agent:f6-ch15
reviewed_by: ""
---

::: figure fig:f6-15-opening-plate {fig=f6-15-opening-plate width=1 alt="Bên trái, một túi vải treo dưới chiếc cân lò xo, và một đường đứt nét cho thấy con chim cánh cụt ở trong. Bên phải, một con chim cánh cụt Gentoo đứng cạnh chiếc thước dựng thẳng, và hai đường đứt nét đánh dấu hai đầu của cánh chèo. Giữa hai hình là một dấu ngã lớn. Bên dưới, ba thứ ấy đứng thành một công thức của R: mass, dấu ngã, flipper."}
Hai phép đo trên một con chim, và dấu nhỏ nối chúng lại trong ngôn ngữ R. Hình vẽ cho chương này, không theo tỉ lệ. Con chim, chiếc túi và cái thước theo phương pháp của nghiên cứu [@gorman2014].
:::

Trong tập này, bạn đã cân chim cánh cụt bằng một chương trình của mình. Những người bắt các con chim ấy cũng phải tính toán, và bài báo của họ nói họ dùng gì: mọi phép thống kê đều làm trong ngôn ngữ R [@gorman2014].

Họ không phải là những người duy nhất. Một cuộc khảo sát hơn 60 000 bài báo từ 30 tạp chí sinh thái học đã tìm công cụ chính của mỗi phép phân tích. Năm 2008, đó là R trong 11,4 phần trăm số bài, và năm 2017 là 58,0 phần trăm [@lai2019].

Vậy sẽ có ngày bạn mở tập lệnh đứng sau một bài báo về chim, về cây hay về ếch, vì bạn muốn biết người ta đã làm gì. Nhiều dòng trông sẽ quen. Rồi đến một dòng như thế này:

`three <- lm(mass ~ flipper * species, data = birds)`

Nó không có vòng lặp nào, cũng không có công thức nào mà một cuốn sách toán sẽ in ra. Một làn sóng nhỏ đứng ở chỗ bạn chờ dấu bằng, và một dấu sao đứng giữa một độ dài và một cái tên, hai thứ mà không ai nhân được với nhau. Thế nhưng dòng này chứa trọn ý tưởng của một nghiên cứu. Nó nói gì về chim cánh cụt?

## Mục tiêu

Sau chương này bạn có thể:

- đọc to một tập lệnh R ngắn, từng dòng một, bằng lời thường;
- nói mũi tên, đường ống và dấu ngã làm gì, và tìm ra chỗ mà tập lệnh xử lí các giá trị khuyết;
- đổi một công thức mô hình thành một câu về sinh học, và đổi một câu như thế thành công thức;
- đọc một bảng hệ số mà phần lớn các hàng là chênh lệch so với một nhóm gốc;
- nhìn mã của một hình vẽ và nói trước hình sẽ cho thấy gì;
- kiểm tra một phép phân tích trong ngôn ngữ này bằng chính phép phân tích ấy trong ngôn ngữ khác.

## Bạn đã sẵn sàng chưa?

Bốn câu hỏi này nhìn lại các chương trước và Tập F4. Đáp án nằm ở đầu phần lời giải.

::: check chk:f6-15-ready
1. Trong Go, `masses` là một *slice* có ba giá trị. Các vị trí của nó mang số nào? (Chương 5, Nhiều thứ cùng lúc.)
2. Một bảng có NA ở chỗ của một khối lượng. Vì sao đọc nó thành 0 là sai? (Chương 7, Tệp và bảng.)
3. Hàm `fitLine` trả về một độ dốc và một tung độ gốc. Độ dốc nói gì, và đơn vị của nó là gì khi khối lượng tính bằng g còn chiều dài tính bằng mm? (Chương 5.)
4. Một [[regression-line|đường hồi quy]] được chọn sao cho tổng của một số bình phương là nhỏ nhất. Đó là những bình phương nào? (Tập F4, Chương 14.)
:::

## Bản đồ của chương

@fig:f6-15-chapter-map cho thấy sáu trạm. Hai trạm đầu dạy vừa đủ R để đi theo một bảng qua một tập lệnh. Hai trạm tiếp theo nói về dấu ngã, và hai trạm cuối nói về hình vẽ và về các ngôn ngữ khác.

::: figure fig:f6-15-chapter-map {fig=f6-15-chapter-map width=1 alt="Một con đường có sáu trạm được đánh số, mỗi trạm có một hình nhỏ. Một, vectơ, ba chiếc hộp xếp thành hàng. Hai, đường ống, ba bảng nhỏ thấp dần có mũi tên ở giữa. Ba, dấu ngã cỡ lớn. Bốn, một đường hay ba, ba đường khác màu. Năm, các lớp, ba tờ giấy xếp chồng. Sáu, ba ngôn ngữ, ba trang giấy có chữ Go, Py và R."}
Sáu trạm, mỗi mục một trạm, từ @sec:a-language-made-for-tables đến @sec:one-analysis-three-languages.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một vectơ trong R giữ bốn khối lượng cơ thể, và một trong số đó là NA. `mean` cho ra gì: trung bình của ba số còn lại, một trung bình có số không ở trong, hay một thứ khác?
2. Một đường thẳng qua cả 342 con chim cánh cụt nói rằng con chim có cánh chèo dài hơn 1 mm thì nặng hơn 49,7 g, tính trung bình. Bạn vẽ riêng cho mỗi loài trong ba loài một đường. Ba độ dốc sẽ nằm quanh 49,7, sẽ đều lớn hơn, hay phần lớn sẽ nhỏ hơn?

@sec:a-language-made-for-tables trả lời câu thứ nhất, và @sec:one-slope-or-three trả lời câu thứ hai.
