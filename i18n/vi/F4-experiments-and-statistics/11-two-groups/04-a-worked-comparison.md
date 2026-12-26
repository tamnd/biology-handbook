---
title: Một phép so sánh có lời giải
source: content/F4-experiments-and-statistics/11-two-groups/04-a-worked-comparison.md
source_hash: 26dd6e63
translator: agent:f4-ch11
reviewed_by: ""
---

Hãy lấy một câu hỏi hai nhóm thật và đưa nó qua bằng tay. Bạn trồng cây mầm trong hai khay. Mười cây được thêm một dưỡng chất vào nước, mười cây được nước thường làm đối chứng, và sau hai tuần bạn đo chiều dài rễ của mỗi cây bằng milimét. Bạn vẽ hai mươi điểm thành hai cột trước, như Chương 6 đã dạy, và cột điều trị nằm cao hơn, không có chỗ tách và không có giá trị xa lẻ ở nhóm nào. Các độ trải trông hơi rộng hơn ở nhóm điều trị, nên bạn sẽ giữ hai độ trải tách rời và dùng dạng Welch. Từ các con số thô bạn tính ra, theo cách Chương 7 đã đặt, trung bình và độ lệch chuẩn của mỗi nhóm:

- điều trị: $n_1 = 10$ rễ, trung bình $\bar{x}_1 = 12.5$ mm, độ lệch chuẩn $s_1 = 2.0$ mm;
- đối chứng: $n_2 = 10$ rễ, trung bình $\bar{x}_2 = 10.1$ mm, độ lệch chuẩn $s_2 = 1.2$ mm.

Trước hết là tín hiệu, khoảng cách giữa các trung bình:

$$ \bar{x}_1 - \bar{x}_2 = 12.5 - 10.1 = 2.4 \text{ mm}. $$

Rồi đến nhiễu. Tính phương sai của mỗi trung bình, $s_1^2 / n_1 = 4.0 / 10 = 0.40$ và $s_2^2 / n_2 = 1.44 / 10 = 0.144$, cộng chúng để được phương sai của khoảng cách, $0.40 + 0.144 = 0.544$, rồi lấy căn bậc hai cho sai số chuẩn của khoảng cách:

$$ \sqrt{0.544} = 0.74 \text{ mm}. $$

Giờ đến thống kê t, tín hiệu trên nhiễu:

$$ t = \frac{2.4}{0.74} = 3.3. $$

Khoảng cách lớn hơn ba lần nhiễu của chính nó một chút. Để đọc nó, bạn cần bậc tự do. Số được chỉnh của Welch cho các con số này ra khoảng 15, kém một chút so với số gộp $10 + 10 - 2 = 18$ vì hai độ trải khác nhau. Trên đường cong t cho 15 bậc tự do, một giá trị 3,3 nằm xa tít ngoài đuôi. Tình cờ, không có khác biệt thật giữa các khay, sẽ cho một khoảng cách lớn ngang vậy hoặc hơn khoảng 5 lần trong 1000. Đó là giá trị p, gần 0,005, và nó đủ nhỏ để nói dưỡng chất có một hiệu ứng mà may rủi không giải thích được.

Đáng nói kết quả theo cách kia, như một khoảng thay vì một phán quyết. Khoảng cách là 2,4 mm, và sai số chuẩn của nó là 0,74 mm. Một khoảng tin cậy loại ở Chương 8 lấy khoảng cách và với ra mỗi bên khoảng hai lần sai số chuẩn, cho ra tầm 0,8 mm đến 4,0 mm làm dải các khoảng cách mà dữ liệu tương hợp. Khoảng không chứa không, cùng một thông điệp với giá trị p nhỏ, nhưng nó mang nhiều hơn: nó nói hiệu ứng thật khó mà nhỏ hơn khoảng 0,8 mm hoặc lớn hơn khoảng 4,0 mm. Một phép kiểm định cho bạn biết có hay không; một khoảng cho bạn biết bao nhiêu, và chắc đến đâu.

::: example ex:f4-11-reading-a-small-t (Một khoảng cách bạn không thể tin)
Một nghiên cứu thứ hai so hai loại thức ăn cho chuột và tìm thấy một khoảng cách 1,5 gam ở trung bình tăng cân, với sai số chuẩn của khoảng cách là 1,4 gam. Thống kê t là 1,5 trên 1,4, gần 1,1, nên khoảng cách cỡ bằng nhiễu của chính nó. Trên đường cong t đây là một giá trị tầm thường, loại mà tình cờ cho ra luôn, với một giá trị p gần 0,3. Nghiên cứu chưa cho thấy các loại thức ăn khác nhau. Nó cũng chưa cho thấy chúng như nhau: một khác biệt thật rất có thể đang ở đó, giấu dưới một nhiễu quá lớn để thấy xuyên qua. Cách chữa không phải một phép kiểm định khác mà là thêm dữ liệu hoặc đo chặt hơn, điều sẽ thu nhỏ nhiễu và để một khoảng cách thật hiện ra.
:::

::: check chk:f4-11-read-interval
Phép so sánh cho một khoảng cách 2,4 milimét với một khoảng tin cậy 95 phần trăm khoảng 0,8 đến 4,0 milimét. Hãy nêu một điều mà khoảng nói cho bạn mà phán quyết mộc "khác biệt là thật" bỏ sót.
:::

Phép kiểm định t và phép kiểm định hoán vị của Chương 9 trả lời cùng câu hỏi và, trên dữ liệu như thế này, cho cùng câu trả lời. Phép kiểm định hoán vị xáo trộn hai mươi nhãn giữa hai nhóm hàng nghìn lần, tính khoảng cách cho mỗi lần xáo, và đếm xem khoảng cách sau khi xáo đạt tới 2,4 mm hoặc hơn bao lâu một lần. Tỷ lệ đó là một giá trị p tìm ra bằng đếm trực tiếp, không tựa trên đường cong nào cả. Phép kiểm định t đạt tới gần đúng cùng giá trị p bằng một công thức ngắn, vì đường cong t là hình mà các khoảng cách sau khi xáo mang lấy khi các nhóm có dạng chuông. Nơi các nhóm có dạng chuông và cỡ khá, dùng cái nào sẵn trong tay cũng được. Nơi chúng nhỏ, lệch hoặc giữ một giá trị xa lẻ, hãy dựa vào phép kiểm định hoán vị, cái không đòi hỏi gì về hình dạng, và để phép kiểm định t làm cái kiểm tra nhanh.
