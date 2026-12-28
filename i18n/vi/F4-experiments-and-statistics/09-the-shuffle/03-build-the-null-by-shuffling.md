---
title: Dựng phân bố không bằng cách xáo
source: content/F4-experiments-and-statistics/09-the-shuffle/03-build-the-null-by-shuffling.md
source_hash: 259caa89
translator: agent:f4-ch09
reviewed_by: ""
---

Giờ bạn đã có hai mảnh mà phép kiểm định cần: cái ý rằng các nhãn là tùy ý dưới lời khẳng định tẻ nhạt, và một con số duy nhất, hiệu hai trung bình, cho điểm bất kì lần chia nhãn nào. Hãy ghép hai mảnh lại. Lấy sáu chiều dài rễ, chia hai thẻ trên chúng theo mọi cách cỗ máy ngẫu nhiên có thể, và tính hiệu hai trung bình cho mỗi lần chia. Kết quả là một danh sách các giá trị mà thống kê nhận khi các nhãn không mang nghĩa gì. Danh sách đó là thước đo bạn so kết quả thật của mình với nó, và việc dựng nó là trái tim của phép kiểm định.

Hãy bắt đầu bằng cách đếm các lần chia. Bạn đang chọn ba trong sáu rễ nào mang thẻ xử lí; ba cái còn lại mang thẻ đối chứng. Số cách chọn ba thứ trong sáu là hai mươi. Chừng ấy đủ nhỏ để liệt kê từng cái bằng tay, và đó là điều khiến ví dụ này là một chỗ tốt để học phương pháp. Với một mẫu lớn hơn, danh sách lên tới hàng triệu, và @sec:how-many-shuffles nói phải làm gì khi ấy, nhưng ở đây bạn có thể thấy trọn vẹn.

Với mỗi trong hai mươi lần chia, cộng ba rễ xử lí, chia cho ba để ra trung bình xử lí, làm như vậy cho ba rễ đối chứng, và lấy hiệu. Sáu con số là 11, 14, 17, 20, 23 và 26, và tổng của chúng là 111, nên một khi biết tổng xử lí thì tổng đối chứng là 111 trừ đi nó, và hiệu hai trung bình là tổng xử lí trừ đi tổng đối chứng, chia cho ba. Làm qua cả hai mươi lần chia cho ra bảng đếm bên dưới: giá trị của thống kê, và bao nhiêu trong hai mươi lần chia tạo ra nó.

| Hiệu hai trung bình (mm) | Số lần chia |
| --- | --- |
| $-9$ | 1 |
| $-7$ | 1 |
| $-5$ | 2 |
| $-3$ | 3 |
| $-1$ | 3 |
| $+1$ | 3 |
| $+3$ | 3 |
| $+5$ | 2 |
| $+7$ | 1 |
| $+9$ | 1 |

Bảng đếm này là **phân bố không** của thống kê: tập các giá trị mà hiệu hai trung bình nhận qua mọi lần xáo nhãn, cùng với tần suất mỗi giá trị xuất hiện, khi các nhãn không mang thông tin. Nó là bức tranh của ngẫu nhiên thuần cho thí nghiệm này, dựng từ chính sáu con số của bạn và không gì khác.

::: definition def:f4-09-null-distribution (Phân bố không)
Phân bố không của một thống kê kiểm định là tập các giá trị mà thống kê nhận, cùng tần suất mỗi giá trị xuất hiện, khi lời khẳng định rằng xử lí chẳng làm gì là đúng. Với một phép thử hoán vị, bạn dựng nó bằng cách tính thống kê dưới các lần xáo nhãn. Nó là thước đo mà kết quả thật được đọc so với: một kết quả nằm xa ngoài đuôi của phân bố không là kết quả mà riêng ngẫu nhiên hiếm khi cho.
:::
 @fig:f4-09-null-distribution vẽ nó như một biểu đồ cột, một cột cho mỗi giá trị, cột cao bằng số đếm. Hình dạng cân hai bên của không, vì mỗi lần chia có một lần chia soi gương tráo đổi hai thẻ và lật dấu của hiệu. Phần lớn lần chia rơi gần giữa, nơi rễ cao và thấp trộn vào cả hai nhóm, và các khoảng cách rộng ở hai đầu là hiếm.

::: figure fig:f4-09-null-distribution {fig=f4-09-null-distribution width=0.85 alt="Một biểu đồ cột của hiệu hai trung bình nhóm qua cả hai mươi lần chia nhãn. Trục ngang chạy từ trừ chín tới cộng chín milimét theo bước hai; trục dọc là số lần chia, từ không tới ba. Các cột, từ trái sang phải, có chiều cao một, một, hai, ba, ba, ba, ba, hai, một, một, nên hình dạng là một ụ đối xứng tâm ở không mà không có cột đúng tại không. Cột xa bên phải, tại cộng chín, được tô và một mũi tên bên trên đọc quan sát được, chín milimét. Cột đó là lần chia duy nhất rộng bằng kết quả thật."}
Phân bố không của hiệu hai trung bình, vẽ như một biểu đồ cột qua cả hai mươi lần chia. Ụ nằm trên không, nơi các nhóm trộn cho một khoảng cách nhỏ, và các khoảng cách rộng là hiếm. Cột được tô ở xa bên phải là kết quả thật, chín milimét, và nó là khoảng cách rộng nhất mà bất kì lần chia nào tạo ra.
:::

Dựng danh sách này bằng cách xáo nhãn là cả phương pháp, và nó có một tên. Một **phép thử hoán vị** dựng phân bố không của một thống kê bằng cách tính thống kê dưới mọi cách các nhãn có thể được hoán vị trên dữ liệu, rồi đọc kết quả thật so với phân bố đó. Nó không cần đường cong có tên nào và không cần công thức cho độ phân tán của thống kê, vì nó tự làm thước đo bằng cách xếp lại dữ liệu trước mắt. Cùng công thức ấy khớp với bất kì thống kê nào và bất kì hai nhóm nào: giữ cố định các phép đo, xáo các nhãn, cho điểm mỗi lần xáo, và gom các điểm.

::: definition def:f4-09-permutation-test (Phép thử hoán vị)
Một phép thử hoán vị so hai hay nhiều nhóm bằng cách xáo các nhãn nhóm trên các phép đo gộp. Với mỗi lần xáo nó tính một thống kê kiểm định đã chọn, việc này dựng phân bố không của thống kê đó, và nó đọc kết quả thật so với phân bố đó để cho giá trị p. Nó dựa trên việc các nhãn là tùy ý dưới lời khẳng định rằng xử lí chẳng làm gì, và nó không giả định hình dạng có tên nào cho thống kê.
:::

::: lean def:f4-09-permutation-test
:::

::: check chk:f4-09-mirror
Bảng đếm cho thấy một lần chia cho hiệu cộng chín và một lần chia cho trừ chín. Hãy nêu tên hai lần chia, theo ba rễ nào được xử lí, và nói trong một câu vì sao mọi lần chia trong danh sách đều ghép với một lần chia soi gương có dấu ngược.
:::

Danh sách đã dựng xong. Kết quả thật, 9 milimét, nằm ở xa bên phải của nó, khớp với lần chia duy nhất đặt ba rễ dài nhất vào nhóm xử lí. Vị trí đó có nghĩa gì với sức mạnh của bằng chứng là bước tiếp theo: bạn đọc giá trị p trên phân bố này bằng cách đếm các lần chia vươn xa bằng kết quả của bạn.
