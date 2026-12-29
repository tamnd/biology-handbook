---
title: Can thiệp vào gene
source: content/F7-laboratory-methods/12-interfering/index.md
source_hash: "0f5ab307"
translator: agent:f7-ch12
reviewed_by: ""
---

::: figure fig:f7-12-opening-plate {fig=f7-12-opening-plate width=1 alt="Hai hình vẽ mặt lưng để mở của cùng một chiếc radio. Bên trái đủ chín linh kiện nằm đúng chỗ và các nốt nhạc bay ra từ loa. Bên phải linh kiện 7 nằm cạnh radio, chỗ của nó bỏ trống, và một đường răng cưa ghi chữ tiếng rít đi ra."}
Cùng một chiếc radio, khi đủ mọi linh kiện và khi một linh kiện bị lấy ra. Linh kiện 7 có phải là linh kiện chống rít không?
:::

Một chiếc radio cũ đứng trên bàn và phát một bài hát. Bạn rút phích cắm và mở mặt lưng. Bên trong có những điện trở mang các vòng màu, những hộp nhỏ ánh bạc và vài cuộn dây. Bạn lấy ra một linh kiện, cái thứ bảy tính từ bên trái, rồi bật lại.

Chiếc radio rít lên.

Bạn đã làm một thí nghiệm, và nó có kết quả rõ ràng. Có linh kiện 7 thì có nhạc, không có nó thì có tiếng rít. Vậy bạn viết vào sổ: *linh kiện 7 giữ cho radio khỏi rít*. Rồi cô của bạn, người đã sửa radio ba mươi năm, đọc dòng ấy và bật cười. "Cháu nghĩ có ai lắp vào đó một linh kiện chống rít à?"

Chẳng ai làm thế cả. Linh kiện ấy có một công việc tẻ nhạt. Nó giữ cho một điện áp đứng yên. Giờ nó không còn, một chút âm thanh tìm được đường quay về đầu mạch và được làm to lên, rồi lại to lên nữa. Tiếng rít không cho bạn biết linh kiện 7 đã làm gì. Nó cho bạn biết mọi linh kiện *khác* làm gì khi thiếu linh kiện này.

Các nhà sinh học cũng lấy linh kiện ra. Họ cắt một gene khỏi tế bào nấm men, hoặc vặn nhỏ nó đi, rồi xem cái gì hỏng. Nhiều người trong số họ đã từng ghi vào sổ một linh kiện chống rít. **Khi một bộ phận bị lấy khỏi tế bào và có gì đó hỏng, lúc ấy bạn biết được điều gì, và làm sao bạn phân biệt được đó là do bộ phận ấy chứ không phải do cái tua vít của bạn?**

(Câu chuyện chiếc radio là tự đặt. Ý nghĩ đứng sau nó thì cũ hơn. Nhà tâm lí học Richard Gregory đã dùng một chiếc radio hú vào năm 1961 để cảnh báo những người nghiên cứu bộ não bị tổn thương [@gregory1961], và Yuri Lazebnik đã tháo một chiếc radio trên giấy vào năm 2002 [@lazebnik2002].)

## Mục tiêu

Sau chương này bạn có thể:

- nói việc mất một bộ phận cho thấy điều gì, và gọi tên ba điều mà nó không cho thấy;
- giải thích một gene của nấm men được đổi lấy một dấu như thế nào, và sau đó còn phải kiểm tra những gì;
- đọc xem còn lại bao nhiêu protein sau khi một gene bị vặn nhỏ, và nói vì sao con số ấy quan trọng;
- đánh giá một thí nghiệm trong đó gene được trả lại, nhờ bốn cột của nó;
- tính xem theo ngẫu nhiên có thể chờ đợi bao nhiêu chỗ gần khớp với một từ 20 chữ cái;
- gọi tên sáu lí do khiến hai cách loại bỏ một gene cho hai câu trả lời, và một phép thử cho mỗi lí do.

## Bạn đã sẵn sàng chưa?

Hãy trả lời bốn câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ được nêu sau câu hỏi. Các đáp án ở đầu phần lời giải.

::: check chk:f7-12-ready
1. Một bản thấm có một làn chứa tế bào không có gene của protein X. Khi làn này trống, nó cho thấy điều gì? (Chương 2.)
2. Đối chứng nạp mẫu sửa cái gì? (Chương 2.)
3. Bạn gieo mười lần một con xúc xắc bốn mặt. Có bao nhiêu dãy kết quả khác nhau? (Tập F4.)
4. Cứ năm ống thì có một ống gặp một sự cố, mỗi ống theo sự may rủi của riêng nó. Khả năng để cả hai ống cùng gặp là bao nhiêu? (Tập F4.)
:::

## Bản đồ của chương

@fig:f7-12-chapter-map chỉ đường. Mục 1 hỏi xem mất đi một thứ thì nói được gì. Mục 2 và 3 là hai cách *lấy đi*: vĩnh viễn, hoặc một phần. Mục 4 và 5 giữ các phép *kiểm tra*: trả nó lại, và tìm nhát cắt ở nhầm chỗ. Mục 6 dùng tất cả những điều ấy ở nơi mà những người cẩn thận đã nhận được hai câu trả lời.

::: figure fig:f7-12-chapter-map {fig=f7-12-chapter-map width=1 alt="Một bản đồ với sáu ô đánh số thành bốn hàng. Hỏi, một ô rộng: 1 mất đi thì nói được gì. Lấy đi: 2 cắt bỏ, 3 vặn nhỏ. Kiểm tra: 4 trả lại, 5 nhầm gene. Tất cả, một ô rộng: 6 hai phương pháp, hai câu trả lời."}
Đường đi qua chương. Các con số là các mục.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Một chủng nấm men đã mất một gene. Nó mọc nhanh như chủng mẹ. Vậy gene ấy có phải là không làm gì không?
2. Một gene bị vặn nhỏ cho đến khi chỉ còn 22 phần trong 100 lượng protein của nó. Tế bào trông vẫn như trước. Bạn có được nói rằng chúng không cần protein này không?

@sec:take-it-away-and-look trả lời câu thứ nhất, và @sec:a-gene-turned-down trả lời câu thứ hai.
