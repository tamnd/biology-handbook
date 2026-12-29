---
title: Để lại dấu vết
source: content/F6-programming-for-biologists/16-leaving-a-trail/index.md
source_hash: "1bafb96f"
translator: agent:f6-ch16
reviewed_by: ""
---

::: figure fig:f6-16-opening-plate {fig=f6-16-opening-plate width=1 alt="Sáu bình tam giác đứng thành hàng, và bình cuối cùng bị đục. Dưới mỗi bình có một ống nhỏ đựng tế bào đông lạnh, đặt trên một ngăn của tủ đông. Từ ống thứ tư, một mũi tên dẫn xuống một bình mới."}
Một thí nghiệm dài với vi khuẩn và chiếc tủ đông của nó. Có người lấy một ống cũ từ trên ngăn, rã đông nó, và để thời điểm ấy xảy ra lần nữa. Hình vẽ cho chương này, theo câu chuyện trong [@blount2008]. Mỗi bình thay cho nhiều bình.
:::

Năm 1988, mười hai bình chứa vi khuẩn *Escherichia coli* được đưa vào cùng một căn phòng ấm, trong phòng thí nghiệm của Richard Lenski. Mỗi ngày có người chuyển một phần trăm của mỗi dịch nuôi sang một bình có thức ăn mới. Vi khuẩn sinh sôi cho đến khi hết thức ăn, khoảng 6,6 thế hệ một ngày.

Trong dịch còn có citrate, thứ mà loài vi khuẩn này không ăn được khi có oxygen. Suốt hơn 30 000 thế hệ, không quần thể nào trong mười hai quần thể biết dùng nó. Rồi một bình bị đục. Trong quần thể ấy có những tế bào ăn được citrate, và chúng có nhiều thức ăn hơn hẳn trước đó [@blount2008].

Đó là một lần may mắn duy nhất, hay đã có gì đó thay đổi từ rất lâu trước? Ở phần lớn thí nghiệm, không ai trả lời được, vì quá khứ đã mất. Ở đây thì không. Cứ 500 thế hệ, nhóm nghiên cứu lại đông lạnh một phần của mỗi quần thể, và các tế bào đông lạnh vẫn sống. Thế là họ rã đông tế bào từ nhiều thời điểm của quá khứ và để lịch sử chạy lại. Trong 17 dịch nuôi mới đã xuất hiện tế bào ăn citrate, và cả 17 đều bắt đầu từ tế bào của thế hệ 20 000 trở về sau.

Năm 1988 không ai biết ống nào sẽ có ích. Chính vì thế mà mỗi thời điểm phải có một ống.

Các chương trình của bạn trong mười lăm chương vừa qua cũng lớn lên từng bước nhỏ, và phần lớn các bước ấy đã mất. Bạn có quay lại được thứ Ba tuần trước không? Một người lạ có chạy được phân tích của bạn và nhận được các con số của bạn không? Năm năm nữa, chính bạn có chạy lại được không?

## Mục tiêu

Sau chương này bạn có thể:

- giữ lại mọi phiên bản của một dự án, mỗi phiên bản kèm một câu nói vì sao có nó;
- tìm ra phiên bản mà lỗi lọt vào, và rút lại đúng một thay đổi ấy;
- ghi lại ngôn ngữ nào, gói nào và dữ liệu nào đã làm ra một kết quả, để một máy khác dùng được đúng những thứ đó;
- đọc giấy phép của một bộ dữ liệu, viết lời ghi công mà nó đòi hỏi, và chọn giấy phép cho sản phẩm của mình;
- coi mã nguồn do máy viết như công việc của một người khác: đọc, kiểm thử, và nói rằng mình đã dùng nó;
- ghép trọn một dự án, từ câu hỏi đến hình vẽ, rồi trao nó cho một người lạ.

## Bạn đã sẵn sàng chưa?

Bốn câu hỏi này nhìn lại các chương trước và Tập F4. Đáp án nằm ở đầu phần lời giải.

::: check chk:f6-16-ready
1. Một bài kiểm thử so sánh những gì, và câu trả lời đúng từ đâu mà có? (Chương 6, Kiểm thử.)
2. `strconv.Atoi("")` trả về hai thứ. Mỗi thứ đáng giá bao nhiêu? (Chương 7, Tệp và bảng.)
3. Bạn hỏi một *map* chứa các số đếm về một cái tên không có trong đó. Bạn nhận được gì? (Chương 5, Nhiều thứ cùng lúc.)
4. [[reproducibility|Khả năng tái lập]] đòi hỏi gì ở một báo cáo? (Tập F4, Chương 16.)
:::

## Bản đồ của chương

Một dự án nhỏ đi suốt cả chương, và câu hỏi của nó là về chim sẻ. @fig:f6-16-chapter-map cho thấy con đường của nó.

::: figure fig:f6-16-chapter-map {fig=f6-16-chapter-map width=1 alt="Một con đường có bảy trạm được đánh số: một thư mục có dấu hỏi, một hàng phiên bản có nhánh rẽ, một phiên bản bị gạch chéo với mũi tên quay lại, một ổ khoá, một tờ giấy có dấu niêm phong, một máy tính hiện một chương trình, và một con chim sẻ bên một hình có các cột."}
Bảy trạm, mỗi mục một trạm, từ @sec:could-a-stranger-run-it đến @sec:your-own-project-from-end-to-end.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Với 10 388 chương trình đi kèm các bài báo sinh học và y học, những người nghiên cứu cài được mọi thứ mà chương trình cần. Bao nhiêu chương trình chạy được và cho cùng kết quả như trong bài báo: 9 trên 10, một nửa, hay chưa đến 1 trên 10?
2. Trong một bảng có 1 263 lần nhìn thấy chim sẻ, 180 lần không ghi số chim. Một chương trình bỏ các hàng này ra rồi đếm số lần của mỗi tháng. Nhìn thoáng qua, hình vẽ của mười hai tháng trông có sai không?

@sec:could-a-stranger-run-it trả lời câu thứ nhất, và @sec:a-mistake-and-its-repair trả lời câu thứ hai.
