---
title: Hai nhóm
source: content/F4-experiments-and-statistics/11-two-groups/index.md
source_hash: 99e91ff8
translator: agent:f4-ch11
reviewed_by: ""
---

::: figure fig:f4-11-opening-plate {fig=f4-11-opening-plate width=1 alt="Hai ô, mỗi ô có một nhóm đối chứng và một nhóm điều trị được vẽ thành một cột điểm, với một vạch ngắn ở trung bình của mỗi nhóm. Ô bên trái, mang tiêu đề khoảng cách rõ, có hai cột chặt: các điểm điều trị nằm hẳn trên các điểm đối chứng, và khoảng cách giữa hai trung bình rộng hơn nhiều so với độ tản mát trong mỗi nhóm. Ô bên phải, mang tiêu đề khoảng cách chìm trong độ trải, có cùng hai trung bình cách nhau cùng một quãng, nhưng mỗi cột trải rộng đến mức hai đám mây điểm chồng lên nhau và khoảng cách lạc trong độ tản mát. Cùng một khoảng cách giữa các trung bình lại kể một câu chuyện khác tùy theo nhóm trải rộng đến đâu."}
Cùng một khoảng cách giữa hai trung bình, vẽ hai lần. Các điểm được đặt ra cho chương này. Bên trái hai nhóm chặt, nên khoảng cách giữa các trung bình nổi rõ trên độ tản mát và phương pháp điều trị trông như thật. Bên phải các nhóm trải rộng đến mức hai đám mây chồng lên nhau, và cùng một khoảng cách ấy có thể chỉ là cái may rủi của việc đơn vị nào rơi vào nhóm nào. Một khoảng cách tự nó không nói lên điều gì. Chương này cân khoảng cách giữa hai trung bình với độ trải bên trong các nhóm, và biến cả hai thành một con số bạn có thể kiểm định.
:::

Bạn có hai nhóm phép đo và một câu hỏi: chúng có khác nhau không, hay khoảng cách giữa chúng là loại mà sự tình cờ ném ra? Cây được điều trị cao hơn cây đối chứng một chút, chuột ăn thức ăn mới tăng cân hơn một chút, một thửa ruộng cho năng suất cao hơn thửa kia một chút. Trong mỗi trường hợp bạn thấy một khoảng cách giữa hai trung bình. Khoảng cách tự nó không thể trả lời câu hỏi, vì hai nhóm rút ra từ cùng một nguồn hầu như không bao giờ cho đúng cùng một trung bình. Lần nào cũng có một khoảng cách nào đó, từ cái may rủi của việc đơn vị nào rơi vào nhóm nào. Câu hỏi là liệu khoảng cách bạn thấy có lớn hơn mức cái may rủi ấy mang lại hay không.

Câu trả lời tựa trên một phép so sánh bạn đã gặp trong một đồ thị. Một khoảng cách giữa hai trung bình mang một nghĩa khi các nhóm chặt và một nghĩa khác khi chúng trải rộng. Nếu các điểm trong mỗi nhóm tụ lại gần nhau, một khoảng cách rõ giữa các trung bình khó giải thích bằng may rủi. Nếu các điểm trong mỗi nhóm trải rộng đến mức hai đám mây chồng lên nhau, cùng khoảng cách ấy có thể chẳng là gì. Vậy khoảng cách phải được đọc trên nền của độ trải. Phép kiểm định t là công cụ làm việc đọc này. Nó lấy khoảng cách giữa hai trung bình làm tín hiệu, lấy độ trải bên trong các nhóm làm nhiễu, và chia cái này cho cái kia để được một con số duy nhất, thống kê t, nói cho biết khoảng cách của bạn rộng bằng mấy lần bề rộng của nhiễu.

Một t lớn có nghĩa khoảng cách nổi hẳn trên nhiễu, nên may rủi là một lời giải thích tồi. Một t nhỏ có nghĩa khoảng cách lạc trong nhiễu, nên may rủi giải thích nó dễ dàng. Để biến t thành lời phát biểu mộc rằng sự tình cờ đạt tới một giá trị lớn như thế bao lâu một lần, bạn đối chiếu nó với phân phối t, một đường cong rộng hơn chuông chuẩn khi mẫu nhỏ, vì một mẫu nhỏ để chính độ trải còn thiếu chắc chắn. Từ đó công việc nối vào hai ý của các chương trước. Phép kiểm định t trả lời cùng câu hỏi với phép kiểm định hoán vị của Chương 9, bằng một công thức ngắn thay vì bằng cách xáo trộn, và khoảng cách nó đo có thể được đưa ra kèm một khoảng tin cậy, như ở Chương 8, thay vì chỉ là một phán quyết.

Chương này dựng thống kê t từng mảnh một, vẽ đường cong bạn đọc nó trên đó, làm một phép so sánh hai nhóm bằng tay, và kết thúc với phép kiểm định ghép cặp, phiên bản bạn dùng khi hai nhóm được khớp theo từng đơn vị và sự khớp cho phép bạn triệt tiêu một nhiễu loạn mà nếu không sẽ dìm chết hiệu ứng.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao một khoảng cách giữa hai trung bình không thể đọc tự nó, và gọi tên hai phần, tín hiệu và nhiễu, mà thống kê t đặt đối nhau;
- dựng thống kê t cho hai nhóm: hiệu của các trung bình trên sai số chuẩn của hiệu đó, và nói mỗi mảnh đo cái gì;
- giải thích vì sao phân phối t rộng hơn đường cong chuẩn với một mẫu nhỏ, và bậc tự do đếm cái gì;
- làm một phép so sánh hai nhóm bằng tay từ các trung bình nhóm, các độ trải và các cỡ, rồi đọc kết quả như phép kiểm định hoán vị và khoảng tin cậy cho ra;
- dùng phép kiểm định t ghép cặp khi các đơn vị được khớp, và nói vì sao việc ghép cặp gỡ bỏ một nhiễu loạn mà phép kiểm định hai nhóm để lại trong nhiễu.

## Bạn đã sẵn sàng chưa?

Trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f4-11-ready
1. Trung bình của một tập số là gì, và bạn tính nó thế nào? (Toán học nhà trường.)
2. Độ lệch chuẩn của một nhóm đo cái gì, bằng lời? (Quyển F4, Chương 7.)
3. Sai số chuẩn của một trung bình giảm khi mẫu lớn lên, còn độ lệch chuẩn thì không. Khác biệt giữa hai thứ là gì? (Quyển F4, Chương 8.)
4. Phép kiểm định hoán vị xáo trộn các nhãn nhóm nhiều lần để xem sự tình cờ cho ra một khoảng cách lớn đến đâu. Một lần xáo trộn tượng trưng cho điều gì? (Quyển F4, Chương 9.)
5. Một giá trị p bằng 0,02 ra từ một phép kiểm định. Con số đó nói gì, bằng lời mộc? (Quyển F4, Chương 10.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:f4-11-chapter-map. Hai chặng đầu dựng thống kê t, chặng giữa vẽ đường cong bạn đọc nó trên đó, chặng thứ tư làm một phép so sánh bằng tay, và chặng cuối khớp các đơn vị theo từng cặp.

::: figure fig:f4-11-chapter-map {fig=f4-11-chapter-map width=0.9 alt="Một lối đi với năm chặng, trái sang phải, mỗi chặng có một con số và một biểu tượng nhỏ. Một, tín hiệu trên nhiễu, hai cột điểm ngắn với một khoảng cách giữa các trung bình của chúng. Hai, dựng t, một gạch phân số với một khoảng cách ở trên và một độ trải ở dưới. Ba, đường cong t, một chuông với một chuông cao hơn nét đứt phía sau để cho thấy đường cong t nằm thấp hơn ở giữa và dày hơn ở đuôi. Bốn, một phép so sánh có lời giải, một lưới số nhỏ. Năm, ghép cặp, hai điểm nối bằng một đoạn ngắn. Các chặng đầu dựng nên thống kê, chặng giữa vẽ đường cong của nó, và hai chặng cuối dùng nó."}
Năm chặng, theo thứ tự bạn gặp. Bạn cân tín hiệu với nhiễu ở @sec:signal-over-noise, dựng thống kê t ở @sec:building-the-t, đọc nó trên đường cong t ở @sec:the-t-distribution, làm một phép so sánh bằng tay ở @sec:a-worked-comparison, và khớp các đơn vị theo từng cặp ở @sec:pairing.
:::

## Dự đoán

Viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại. Một dự đoán sai thì có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Hai nhóm cây có các trung bình chênh nhau 2 xentimét. Trong nghiên cứu thứ nhất mỗi nhóm chặt, với độ trải khoảng 1 xentimét; trong nghiên cứu thứ hai mỗi nhóm trải khoảng 5 xentimét. Trong nghiên cứu nào khoảng cách 2 xentimét là bằng chứng mạnh hơn về một khác biệt thật, và vì sao?
2. Bạn so một phương pháp điều trị với một đối chứng theo hai cách. Cách thứ nhất bạn lấy ngẫu nhiên mười cây cho mỗi nhóm. Cách thứ hai bạn lấy mười cặp cây, mỗi cặp trồng cạnh nhau, một cây được điều trị và một cây không. Cách nào bạn mong bắt được một hiệu ứng nhỏ chắc chắn hơn, và vì sao?

@sec:signal-over-noise trả lời câu hỏi thứ nhất, và @sec:pairing trả lời câu hỏi thứ hai.
