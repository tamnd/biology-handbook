---
title: Tóm tắt
source: content/F4-experiments-and-statistics/09-the-shuffle/summary.md
source_hash: 4a0744a0
translator: agent:f4-ch09
reviewed_by: ""
---

- Nếu xử lí chẳng làm gì, các nhãn nhóm là tùy ý: chúng không đổi phép đo nào, nên dữ liệu lẽ ra đã trông y hệt dưới bất kì lần xáo nào của chúng (@sec:the-labels-are-arbitrary). Nhãn có thể được chia ra theo bất kì thứ tự nào mà không đổi dữ liệu thì là khả hoán, và nhãn khả hoán là điều mà lời khẳng định rằng xử lí chẳng làm gì muốn nói bằng lời mộc mạc.
- Để so hai nhóm bạn gói mỗi nhóm lại thành một thống kê kiểm định duy nhất (@def:f4-09-test-statistic). Với phép so hai nhóm, hiệu hai trung bình nhóm là lựa chọn tự nhiên, và với các rễ đã đo nó ra một khoảng cách 9 milimét, xử lí dẫn trước (@sec:choose-a-statistic).
- Dựng phân bố không bằng cách xáo các nhãn trên các phép đo cố định và tính thống kê cho mỗi lần xáo (@def:f4-09-null-distribution). Với sáu rễ chia ba chọi ba có hai mươi lần chia, ít đủ để liệt kê, và hiệu hai trung bình chạy từ trừ chín tới cộng chín với một ụ trên không (@def:f4-09-permutation-test).
- Đọc giá trị p như phần của các lần xáo cực đoan ít nhất bằng kết quả thật (@sec:read-the-p-value). Một lần chia trong hai mươi vươn tới cộng 9 milimét, nên giá trị p một phía là 0,05; hai lần chia trong hai mươi vươn tới 9 milimét theo hướng nào cũng được, nên giá trị p hai phía là 0,10. Hãy cố định phía từ câu hỏi trước khi nhìn.
- Với một mẫu quá lớn để liệt kê mọi lần chia, hãy rút một mẫu ngẫu nhiên lớn các lần xáo thay vào đó (@sec:how-many-shuffles). Phần của các lần xáo đó cực đoan bằng kết quả ước lượng giá trị p, và cái rung của ước lượng co lại theo căn bậc hai của số lần xáo, nên nhiều lần xáo hơn làm bức tranh sắc hơn ở một mức giá đã biết.

@fig:f4-09-summary đặt cả chương lên một bức tranh.

::: figure fig:f4-09-summary {fig=f4-09-summary width=0.9 alt="Một bức tranh duy nhất về phép thử hoán vị trong bốn bước, trái sang phải, nối bằng các mũi tên. Thứ nhất, sáu chiều dài rễ thành một cột điểm, ghi gộp sáu cái. Thứ hai, cùng các điểm ấy, giờ ba rỗng và ba đặc theo một thứ tự lẫn lộn, ghi chia các nhãn. Thứ ba, các điểm rỗng và các điểm đặc trong hai cột với một vạch ở mỗi trung bình và một mũi tên giữa hai vạch, ghi cho điểm khoảng cách. Thứ tư, một biểu đồ cột của các khoảng cách với cột thấp ở xa bên phải được tô, ghi đếm cái đuôi. Một dải băng ngang đỉnh đọc nếu xử lí chẳng làm gì, các nhãn là của ta để chia. Một ghi chú ở đáy đọc giá trị p một phía là phần của các lần chia đạt tới khoảng cách thật."}
Cả chương trong một bức tranh. Gộp các phép đo, xáo hai nhãn trên chúng, cho điểm khoảng cách của mỗi lần chia, và các điểm dựng một biểu đồ cột mà cái đuôi được tô là giá trị p một phía. Hãy che các nhãn và nói mỗi bước làm gì và vì sao phần được tô là câu trả lời.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| thống kê kiểm định | @sec:choose-a-statistic |
| phân bố không | @sec:build-the-null-by-shuffling |
| phép thử hoán vị | @sec:build-the-null-by-shuffling |
| một phía và hai phía | @sec:read-the-p-value |

## Kí hiệu

Chương này không dùng kí hiệu nào. Phương pháp là một cách đếm trên các lần xáo của dữ liệu, và các kí hiệu cho giá trị p cùng các thống kê kiểm định mà nó nạp vào bắt đầu ở Chương 10.

## Nhớ lại

Gập sách lại và trả lời ra giấy. Câu hỏi cuối đi tới trước trong tập này.

::: check chk:f4-09-recall
1. Vì sao, nếu xử lí chẳng làm gì, các nhãn nhóm là tùy ý, và điều đó cho bạn làm gì với dữ liệu?
2. Một thống kê kiểm định là gì, và vì sao hiệu hai trung bình nhóm là một lựa chọn công bằng cho phép so hai nhóm?
3. Bạn dựng phân bố không của thống kê ra sao, và nó đại diện cho cái gì?
4. Bạn đọc một giá trị p trên phân bố không ra sao, và khác biệt giữa một phép đếm một phía và một phép đếm hai phía là gì?
5. Khi mẫu quá lớn để liệt kê mọi lần chia, bạn chạy phép kiểm định ra sao, và cái gì đặt độ sắc của giá trị p?
6. Phép thử hoán vị ở đây cho một giá trị p bằng cách đếm. Chương sau đặt tên cho con số đó và hỏi cái gì được coi là nhỏ. Giá trị p nhỏ nhất mà ba rễ chọi ba rễ có thể cho là gì, và vì sao? (Chương này, nhìn tới trước Chương 10.)
:::
