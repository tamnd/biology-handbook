---
title: Ghi chú
source: content/F4-experiments-and-statistics/09-the-shuffle/notes.md
source_hash: fc6366fa
translator: agent:f4-ch09
reviewed_by: ""
---

## Bàn thêm

1. Phép thử hoán vị tự làm thước đo bằng cách xáo dữ liệu, và nó không dựa vào đường cong có tên nào. Vì sao bạn nghĩ các đường cong có tên, như cái đứng sau phép kiểm định t của Chương 11, lại được dạy trước suốt phần lớn thế kỉ qua, khi cú xáo dễ theo dõi hơn? Hãy nghĩ về cái giá tính mỗi cái bằng tay.
2. Chương coi một kết quả là bằng chứng theo nó hiếm tới đâu dưới lời khẳng định rằng xử lí chẳng làm gì. Hiếm có giống như quan trọng không? Một khoảng cách có thể hiếm dưới lời khẳng định tẻ nhạt mà vẫn quá nhỏ để đáng kể ngoài đồng. Hãy nói bạn sẽ tách hai điều đó ra sao.
3. Giá trị p nhỏ nhất mà ba chọi ba có thể cho là một trong hai mươi. Một số ngành vạch một lằn tại 0.05 và gọi một kết quả dưới nó là đáng báo cáo. Điều gì hỏng nếu bạn coi lằn đó như một bức tường, với 0.049 ở một bên và 0.051 ở bên kia? Phép thử hoán vị, nơi giá trị p là một phép đếm các lần chia, giúp bạn thấy cái lằn đúng bản chất của nó ra sao?

Một điều để thử với một bộ bài: chia sáu lá bài, gọi ba lá là xử lí và ba là đối chứng theo chất của chúng, và đọc ra một hiệu của các giá trị mặt. Trộn lại và chia lần nữa, hai mươi lần, và đếm các hiệu. Bạn sẽ dựng một phân bố không bằng tay và cảm nhận phần lớn lần chia rơi gần giữa ra sao.

## Lịch sử

Ý tưởng thuộc về Ronald Fisher, người đã trình bày nó trong *The Design of Experiments* năm 1935 [@fisher1935]. Trong chương đầu của cuốn sách, một quý bà tuyên bố có thể nếm ra sữa hay trà được rót vào cốc trước, và Fisher tính xem tám cốc có thể chia thành bốn rót mỗi kiểu theo bao nhiêu cách, rồi hỏi điểm của quý bà sẽ xuất hiện do ngẫu nhiên bao nhiêu lần. Phép đếm đó trên các cách sắp xếp các nhãn là một phép thử hoán vị, và Fisher dùng nó để lập luận rằng cái lí lẽ của một phép kiểm định nằm trong việc ngẫu nhiên hóa của chính thí nghiệm, không phải trong đường cong giả định nào. Edwin Pitman đặt phương pháp trên một nền vững hơn vào cuối thập niên 1930, cho thấy nó cho một phép kiểm định chính xác cho một khác biệt giữa các nhóm.

Suốt phần lớn thế kỉ, phép kiểm định được ngưỡng mộ mà ít được dùng, vì phép đếm vượt quá tay hay máy tính bàn cho bất kì mẫu thật nào. Chính Fisher dựa vào các đường cong có tên như một cái thay thế làm được cho cú xáo. Tính toán rẻ đã biến phép kiểm định từ một ý nghĩ thành một công cụ: một khi một cỗ máy có thể rút một trăm nghìn lần xáo trong nháy mắt, phép thử hoán vị trở thành một cách mộc mạc và phổ quát để có một giá trị p với ít giả định, và giờ nó là lựa chọn đầu khi hình dạng của một thống kê chưa biết hay mẫu lạ. Bài tổng quan năm 2004 của Michael Ernst trình bày dạng hiện đại và tầm với của nó [@ernst2004].

## Ý tưởng được dùng ở đâu

Cú xáo là cánh cửa nhẹ nhàng nhất vào giá trị p, mà Chương 10 đặt tên và cân nhắc. Phép so hai nhóm của Chương 11 có thể được chạy như một phép thử hoán vị hay như phép kiểm định t, và hai cái khớp sát khi các nhóm là những ụ đều; thấy cú xáo trước khiến giá trị p của phép kiểm định t bớt là một điều bí ẩn. Cùng cái lí lẽ xáo nhãn đó vươn tới các số đếm ở Chương 12, nơi phép kiểm định chính xác của Fisher đếm các bảng mà một phép chia hai nhân hai có thể cho, và nhiều nhóm ở Chương 13. Khắp sinh học, phép thử hoán vị là công cụ được chọn khi dữ liệu không chịu nằm trong một đường cong có tên, từ các màn sàng lọc biểu hiện gene tới sinh thái học, vì nó đòi ít tới thế và phô ra cách làm của nó.

## Sách khác

- *The Design of Experiments* là nơi phép kiểm định ngẫu nhiên hóa bắt đầu; chương đầu của nó dựng ý tưởng từ việc nếm trà [@fisher1935].
- *The Analysis of Biological Data* dạy phép thử hoán vị trên dữ liệu thật bên cạnh các phép kiểm định đường cong có tên, ở mức của tập này [@whitlock2020].

## Các bài báo chính

- Fisher trình bày phép kiểm định như một phép đếm trên các cách sắp xếp mà việc ngẫu nhiên hóa cho phép [@fisher1935].
- Ernst tổng quan phép thử hoán vị hiện đại, tính chính xác và tầm với của nó, và việc tính toán đã làm cho nó thực dụng [@ernst2004].
