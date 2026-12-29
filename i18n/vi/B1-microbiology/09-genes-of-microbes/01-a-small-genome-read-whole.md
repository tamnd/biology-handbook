---
title: Đọc trọn một hệ gene nhỏ
source: content/B1-microbiology/09-genes-of-microbes/01-a-small-genome-read-whole.md
source_hash: "0c528822"
translator: agent:b1-ch09
reviewed_by: ""
---

Tháng 9 năm 1997, một bài báo có tờ gấp dài xuất hiện trên tạp chí *Science*. Frederick Blattner và các cộng sự ở Wisconsin đã đọc toàn bộ DNA của *Escherichia coli* K-12, từng chữ cái một, và tờ gấp vẽ mỗi gene thành một mũi tên nhỏ [@blattner1997]. Chủng này lấy từ phân người, và được giữ ở Stanford làm một chủng vô hại cho các lớp học của sinh viên [@tatum1947].

Bản ghi này mở cho mọi người. Từ đó đến nay nó đã được sửa, và hiện có 4 641 652 cặp base trong một vòng tròn [@enaecolik12]. Chúng tôi lấy nó từ kho lưu trữ công cộng và vẽ @fig:b1-09-genome-circle từ đó, không thêm gì bằng tay.

## Đọc vòng tròn như thế nào

::: figure fig:b1-09-genome-circle {fig=b1-09-genome-circle width=1 alt="Một vòng tròn vẽ từ bản ghi mở của hệ gene Escherichia coli K-12. Hai dải dày gồm những vạch nhỏ cho thấy 4 318 gene của protein, dải ngoài cho mạch này và dải trong cho mạch kia. Bảy tam giác bên trong chỉ các nhóm gene của RNA ribosome, bốn trong số đó gần nhau ở phía trên bên trái. Mười hai khối bên ngoài chỉ dấu vết của virus. Điểm bắt đầu sao chép ở phía trên bên trái và điểm đối diện ở phía dưới bên phải. Thang đo chạy theo chiều kim đồng hồ từ 0 đến 4,5 triệu cặp base. Ở bên phải, một đoạn 9 500 cặp base được phóng to. Các gene lacA, lacY, lacZ, lacI và mhpR là những mũi tên sang trái và mhpA là một mũi tên sang phải, giữa chúng có rất ít chỗ trống."}
Hệ gene của *E. coli* K-12, vẽ từ bản ghi U00096.3 [@enaecolik12]. Các số bên trong đếm theo triệu cặp base. "Đầu" là nơi việc sao chép bắt đầu, và "cuối" là điểm đối diện. Ở phía trên bên phải, một đoạn được phóng to khoảng 100 lần.
:::

Hãy bắt đầu từ số không ở trên cùng. Vị trí ấy do những người làm bản đồ chọn, vì vòng tròn không có chữ cái đầu tiên của riêng nó. Đi theo chiều kim đồng hồ. Mỗi vạch nhỏ là một gene của một protein, và có 4 318 vạch. Các vạch ở dải ngoài được đọc theo chiều kim đồng hồ, còn các vạch ở dải trong được đọc theo chiều ngược lại, từ mạch kia. Không mạch nào là mạch gene duy nhất: 2 103 gene nằm trên mạch này và 2 215 gene trên mạch kia.

Bảy tam giác đánh dấu các gene của RNA trong [[ribosome]]. Phần lớn các gene chỉ có một bản. Những gene này có bảy bản, và một tế bào lớn nhanh cần nhiều ribosome.

Bây giờ hãy nhìn đoạn phóng to. Các gene *lacZ*, *lacY* và *lacA* đứng nối nhau và chỉ cùng một hướng. *E. coli* đọc chúng thành một thông điệp, nên một công tắc bật cả ba. Tập G2 kể công tắc ấy hoạt động ra sao. Giữa gene này và gene kế tiếp chỉ có vài chục chữ cái.

::: example ex:b1-09-how-tight (Các gene xếp chặt đến đâu?)
*Số chữ cái cho mỗi gene.* Vòng tròn có 4 641 652 cặp base và 4 318 gene của protein, nên cứ $4641652/4318 \approx 1075$ cặp base có một gene.

*Số chữ cái nằm trong gene.* Đếm trong bản ghi, các gene của protein chiếm 86,3 phần trăm số chữ cái. Các công tắc nằm trong phần còn lại.

*So sánh.* Một hệ gene người dài khoảng 3 100 triệu cặp base có khoảng 20 000 gene của protein, tức cứ 155 000 cặp base có một gene. Mỗi gene có chỗ rộng gấp khoảng 140 lần. Trong hệ gene của chúng ta, cứ một trăm chữ cái chỉ có một hoặc hai chữ mã hoá cho protein [@alberts2023].
:::

Vậy hệ gene của vi khuẩn vừa ngắn vừa đặc. Điều đó có cái giá của nó: trong mười vết cắt ngẫu nhiên, hơn tám vết đi xuyên qua một gene.

::: example ex:b1-09-thread-and-cell (Một sợi chỉ trong một tế bào)
Mỗi cặp base làm sợi dài thêm \qty{0.34}{nm}. Vòng tròn mở ra dài $4641652 \times \qty{0.34}{nm} = \qty{1.58e6}{nm} = \qty{1.58}{mm}$.

Một tế bào *E. coli* dài khoảng \qty{2}{\micro m} [@milo2015]. Vậy sợi ấy dài gấp khoảng 790 lần tế bào chứa nó. Nó nằm cuộn gập trong [[nucleoid>|vùng nhân]], phần mà Chương 3 mô tả.
:::

## Một manh mối trong các chữ cái

Tế bào sao chép vòng tròn của nó trước khi phân chia. Việc sao chép bắt đầu ở một nơi, gọi là *điểm khởi đầu*. Hai cỗ máy sao chép rời nơi ấy theo hai hướng ngược nhau và gặp nhau ở phía bên kia. Trong bản ghi, điểm khởi đầu là một đoạn gần vị trí 3 925 800, ở phía trên bên trái của @fig:b1-09-genome-circle.

Bạn có thấy được nơi ấy chỉ từ các chữ cái không? Năm 1996, Jean Lobry đếm các chữ cái của một mạch và thấy G và C không nhiều như nhau trong mạch ấy [@lobry1996]. Trên một nửa vòng tròn, mạch này có G nhiều hơn C một chút, và trên nửa kia thì ít hơn một chút. Mạch được sao chép liên tục là mạch có thêm G. Ở điểm khởi đầu, vai trò của hai mạch đổi cho nhau, và dấu của hiệu số cũng đổi.

Sự khác biệt nhỏ, và trong một đoạn ngắn thì may rủi che mất nó. Andrei Grigoriev làm nó hiện ra bằng một phép cộng [@grigoriev1998]. Hãy đi dọc theo mạch, cộng một cho mỗi G, trừ một cho mỗi C, và giữ tổng dồn. Nơi nào G nhiều hơn, tổng đi lên. Nơi nào C nhiều hơn, tổng đi xuống. Nó đổi chiều ở điểm khởi đầu và một lần nữa ở gần phía đối diện.

::: lab lab:b1-09-genome-in-windows (Tìm điểm khởi đầu bằng bút chì) {kind=data data=ecoli-genome minutes=50}
*Câu hỏi.* Việc sao chép bắt đầu ở đâu trên vòng tròn, nếu chỉ xét theo các chữ cái?

*Dự đoán của bạn.* Mạch của bản ghi được đọc theo chiều kim đồng hồ. Ở điểm khởi đầu, tổng dồn sẽ cao nhất hay thấp nhất?

*An toàn.* Đây là việc làm trên giấy. Không có gì trong đó là vật sống.

*Bạn cần.* Giấy kẻ ô, một cây bút chì và một máy tính bỏ túi. Bảng cho số chữ G và C trên một mạch, do chúng tôi đếm trong mười khối của bản ghi.

| Khối | Từ (cặp base) | G | C |
| --- | --- | --- | --- |
| 1 | 1 | 133 865 | 125 206 |
| 2 | 500 001 | 131 543 | 123 808 |
| 3 | 1 000 001 | 128 796 | 120 692 |
| 4 | 1 500 001 | 120 471 | 126 865 |
| 5 | 2 000 001 | 121 244 | 129 844 |
| 6 | 2 500 001 | 123 135 | 131 948 |
| 7 | 3 000 001 | 123 548 | 131 915 |
| 8 | 3 500 001 | 125 755 | 130 369 |
| 9 | 4 000 001 | 132 521 | 124 618 |
| 10 | 4 500 001 | 36 559 | 34 826 |

*Các bước.*

1. Với mỗi khối, viết G trừ C, kèm dấu.
2. Cộng lần lượt các hiệu số và viết tổng dồn ở cuối mỗi khối. Bắt đầu từ 0.
3. Vẽ tổng theo vị trí. Nối các điểm bằng thước.
4. Đánh dấu điểm cao nhất và điểm thấp nhất. Nói xem điểm khởi đầu phải nằm giữa những vị trí nào. Khối 8 kết thúc ở 4 000 000.
5. *Đối chứng.* Viết mười hiệu số lên mười mảnh giấy, xáo chúng, và cộng theo thứ tự mới. Bây giờ tổng cao nhất và tổng thấp nhất cách nhau bao nhiêu? Làm như thế năm lần.
6. Nếu bạn có máy tính, hãy mở `data/B1/ecoli-genome/extract/windows.csv`. Tệp này có cùng các số đếm trong 465 cửa sổ, mỗi cửa sổ 10 000 cặp base. Làm lại các bước 1 đến 4.

*Điều gì có thể sai.* Mười khối thì thô, nên chỗ đổi chiều có thể nằm bất cứ đâu trong hai khối ở hai bên điểm thấp nhất của bạn. Mười mảnh giấy thì ít, và vài thứ tự cho một đường cong cao do may rủi. Với 465 cửa sổ, điều này hầu như không xảy ra.

*Tiếp theo.* Trong tệp ấy, hãy tính cho mỗi cửa sổ tỉ lệ của G và C cộng lại. Phần lớn các cửa sổ nằm gần 51 phần trăm. Hãy liệt kê những cửa sổ dưới 45, và giữ danh sách cho @sec:genes-carried-by-a-virus.
:::

Với số đếm đầy đủ của 465 cửa sổ, đường cong trông như @fig:b1-09-skew.

::: figure fig:b1-09-skew {fig=b1-09-skew width=1 alt="Một đồ thị đường. Trục ngang là vị trí tính bằng triệu cặp base, từ 0 đến 4,6. Trục đứng là tổng dồn của G trừ C tính bằng nghìn. Đường đi lên từ 0 đến 25 ở 1,55 triệu, ghi là cao nhất, rồi xuống đến trừ 14 ở 3,93 triệu, ghi là thấp nhất, nơi sao chép bắt đầu, và lại đi lên đến trừ 3 ở cuối."}
Tổng dồn của G trừ C trên một mạch của *E. coli* K-12, trong 465 cửa sổ. Chúng tôi đếm các chữ cái trong bản ghi U00096.3 [@enaecolik12].
:::

Điểm thấp nhất nằm trong cửa sổ từ 3 920 001 đến 3 930 000, và điểm khởi đầu mà các thí nghiệm tìm ra nằm trong cửa sổ này. Trong mười khối, tổng thấp nhất đứng sau khối 8, ngay cạnh đúng chỗ ấy. Tổng cao nhất và tổng thấp nhất của số đếm đầy đủ cách nhau 39 183. Chúng tôi dùng một chương trình để xáo các cửa sổ một nghìn lần. Khoảng cách lớn nhất mà may rủi cho là 11 597. Vậy độ dốc thuộc về thứ tự của các cửa sổ, không phải do may mắn.

Các số đếm không cho biết *vì sao* hai mạch khác nhau. Một cách giải thích thường gặp là hai mạch được sao chép theo hai cách khác nhau, nên chúng tích luỹ những thay đổi khác nhau.

Có mười hai khối đứng ngoài vòng tròn trong @fig:b1-09-genome-circle. Những người đọc hệ gene gọi chúng là dấu vết của virus. Đây là dấu hiệu đầu tiên cho thấy không phải mọi phần của DNA này đều đến từ tế bào mẹ.

::: check chk:b1-09-cut-in-the-circle
Một đoạn DNA tưởng tượng rơi vào một chỗ ngẫu nhiên trong hệ gene của *E. coli* K-12. Khả năng nó làm hỏng một gene của protein là bao nhiêu? Trong tế bào người, câu trả lời có tương tự không?
:::

::: check chk:b1-09-other-strand
Giả sử trong bài thực hành bạn đã dùng mạch kia, đọc theo cùng chiều kim đồng hồ. Đường cong sẽ trông như thế nào, và điểm khởi đầu sẽ ở đâu?
:::
