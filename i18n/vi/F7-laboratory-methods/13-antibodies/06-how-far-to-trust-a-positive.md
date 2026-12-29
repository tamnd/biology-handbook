---
title: Tin một kết quả dương đến đâu
source: content/F7-laboratory-methods/13-antibodies/06-how-far-to-trust-a-positive.md
source_hash: "1663262d"
translator: agent:f7-ch13
reviewed_by: ""
---

"Phép thử đúng chín lần trong mười" nghe như "tôi đúng với khả năng chín phần mười". Đó là hai câu khác nhau, và chỉ câu thứ nhất nói về phép thử.

Bạn đã gặp chuyện này ở Chương 10 của Tập F4. Ở đó, nhiều ý sai và ít ý đúng đi qua cùng một phép thử, và báo động giả chiếm một phần lớn trong các phát hiện (@ex:f4-10-false-share). Điều mới ở đây là hệ quả cho một phòng thí nghiệm: thí nghiệm thứ hai nào đáng đồng tiền?

## Một bộ sưu tập nghìn lọ

::: example ex:f7-13-library (Một nghìn lọ, một phép thử)
*Ví dụ với số liệu tự đặt.* Một bộ sưu tập có 1 000 kháng thể, và 400 trong số đó tìm ra protein của mình và chỉ protein ấy. Bạn thử từng cái trên bản thấm và chỉ hỏi: có một vạch ở đúng độ cao không? Trong các lọ tốt, 90 phần trăm vượt qua. Trong các lọ xấu, 20 phần trăm cũng vượt qua, vì một protein sai có thể tình cờ có đúng kích thước.
$$ 400 \times 0.9 = 360, \quad 600 \times 0.2 = 120 $$
Vậy 480 lọ vượt qua, và $360/480 = 0.75$ trong đó là tốt. Cứ bốn lọ được "có" thì một lọ xấu, dù phép thử trông tử tế. @fig:f7-13-value (a) cho thấy phép đếm.

*Còn nếu chỉ 100 trong 1 000 lọ là tốt?* Khi ấy 90 lọ tốt và 180 lọ xấu vượt qua, và $90/270 = 0.33$. Phép thử vẫn thế. Ý nghĩa của tiếng "có" thì không.
:::

::: proposition prop:f7-13-value-of-a-positive (Giá trị của một kết quả dương)
Một phương pháp nói có với một phần $s$ của các trường hợp đúng và với một phần $f$ của các trường hợp sai. Cả hai lớn hơn 0, và chúng như nhau cho mọi trường hợp. Gọi $q$ là phần các trường hợp đúng trước phép thử, với $0 < q < 1$. Trong những trường hợp mà phương pháp nói có, phần đúng là
$$ \frac{s q}{s q + f (1 - q)} $$
Giá trị này tăng theo $q$.
:::

::: proof
Lấy $N$ trường hợp. Khi ấy $q N$ là đúng, và $(1 - q) N$ là sai.

Phương pháp nói có với $s q N$ trường hợp đúng và với $f (1 - q) N$ trường hợp sai. Vậy nó nói có tất cả $s q N + f (1 - q) N$ lần. Phần đúng trong đó là $s q N$ chia cho tổng ấy. Thừa số $N$ có ở cả trên và dưới nên mất đi, và ta được công thức.

Với phần thứ hai, hãy chia cả trên và dưới cho $s q$, một số khác 0. Giá trị trở thành
$$ \frac{1}{1 + \frac{f}{s} \cdot \frac{1 - q}{q}} $$
Mà $\frac{1 - q}{q}$ cũng là $\frac{1}{q} - 1$. Khi $q$ tăng, $\frac{1}{q}$ giảm, và $\frac{1}{q} - 1$ cũng giảm. Nó được nhân với $\frac{f}{s}$, một số lớn hơn 0, nên tích cũng giảm. Phần dưới gạch nhỏ đi, và một chia cho một số dương nhỏ hơn thì lớn hơn. Vậy giá trị tăng theo $q$.
:::

Chương trình máy tính Lean kiểm được phần toán của một chứng minh như thế, chứ không kiểm được ống nghiệm. Một kháng thể có bám vào đích của nó không thì không phải là câu hỏi cho Lean.

::: figure fig:f7-13-value {fig=f7-13-value width=1 alt="Bên trái, 100 ô vuông nhỏ, mỗi ô là mười lọ: 40 ô kháng thể tốt và 60 ô kháng thể xấu; 36 ô tốt và 12 ô xấu vượt qua phép thử. Bên phải, một đường cong của giá trị một tiếng có theo phần kháng thể tốt trước phép thử. Nó tăng từ 0 đến 1, đi qua 0,33 tại 0,1 và 0,75 tại 0,4. Một mũi tên dẫn từ 0,75 trên trục dưới lên 0,96 trên một đường cong thứ hai của một phép thử độc lập."}
(a) Bộ sưu tập sau một phép thử, theo các ô mười lọ. (b) Giá trị của một tiếng "có" tuỳ vào những gì bạn có trước đó. Phép thử thứ hai bắt đầu ở nơi phép thử thứ nhất kết thúc.
:::

## Thêm một lần, hay theo cách khác?

Một lọ đã vượt qua. Bạn vẫn chưa chắc, và bạn có một ngày. Bạn có thể chạy lại đúng bản thấm ấy. Hoặc bạn có thể hỏi một phép thử loại khác.

Hãy nghĩ đến một lọ xấu đã vượt qua. Vì sao nó vượt qua? Vì nó bám vào một protein sai tình cờ có kích thước của X. Ngày mai protein này vẫn có kích thước ấy. Cái lọ sẽ lại vượt qua, và 119 lọ kia cũng thế. Giá trị vẫn là 0,75. Bạn đã trả một ngày để biết rằng tay mình vững.

::: example ex:f7-13-second-way (Một cách thứ hai)
*Ví dụ với số liệu tự đặt.* Lấy 480 lọ đã vượt qua bản thấm. Với chúng, giờ $q$ là 0,75. Phép thử thứ hai hỏi xem tín hiệu có giảm không khi tế bào làm ít RNA thông tin của X hơn. Trong các lọ tốt, 80 phần trăm vượt qua, và trong các lọ xấu là 10 phần trăm, vì protein sai không biết gì về gene của X.
$$ 360 \times 0.8 = 288, \quad 120 \times 0.1 = 12, \quad 288/300 = 0.96 $$
Công thức cho cùng kết quả khi bạn đặt 0,75 vào $q$, 0,8 vào $s$ và 0,1 vào $f$. Từ một lọ xấu trong bốn, nay còn một lọ xấu trong hai mươi lăm.
:::

Đây là câu trả lời cho câu dự đoán thứ hai. Điểm mấu chốt không phải là phép thử thứ hai tốt hơn. Với các lọ tốt nó còn kém hơn. Điểm mấu chốt là nó *hỏng vì một lí do khác*.

Vậy làm lại có vô ích không? Không. Nó giúp chống những lỗi do may rủi: một giọt trượt ra ngoài giếng, một bọt khí trong màng, một làn không đều. Một lỗi như thế không đến hai lần ở cùng một chỗ. Làm lại thì gỡ được may rủi, còn cách thứ hai thì gỡ được một nguyên nhân. Trước khi chọn, hãy tự hỏi bạn sợ cái nào.

## Năm cách để hỏi

Năm 2016, một nhóm quanh Mathias Uhlén viết ra năm cách để thử một kháng thể [@uhlen2016]. Chúng đứng trên những cái chân khác nhau.

1. Lấy gene đi hoặc hạ nó xuống, rồi xem tín hiệu có giảm không.
2. So nhiều mẫu với một phép đo không dùng kháng thể, ví dụ đo RNA thông tin hay cân phân tử. Hai bên có cùng lên cùng xuống không?
3. Dùng một kháng thể khác bám vào một mảng khác. Hai cái có khớp nhau không?
4. Đưa cho tế bào gene ấy, hay một phiên bản mang dấu hiệu riêng.
5. Kéo ra thứ mà kháng thể giữ, rồi cân nó. Chương 14, Cân phân tử, cho thấy cách làm ấy cho ra một cái tên thế nào.

Không cách nào hoàn hảo. Hai kháng thể có thể cùng có một đích sai, và RNA thông tin với protein không phải lúc nào cũng đi cùng nhau. Nhưng khó có chuyện chúng cùng sai một lúc.

*Cái gì được đo?* Phần câu trả lời đúng trong số các câu trả lời "có". *Cái gì được giả định?* Rằng $s$ và $f$ như nhau cho mọi trường hợp, và rằng phép thử thứ hai không lặp lại lỗi của phép thử thứ nhất. *Người đọc nên đòi xem gì?* Hai loại bằng chứng, chứ không phải một loại hai lần.

## Một protein trong một tập bản đồ

Human Protein Atlas (Tập bản đồ protein người) đã nhuộm các lát mô người bằng hàng nghìn kháng thể và đưa các bức hình lên mạng [@hpa2026]. Với insulin có bốn kháng thể. Insulin được làm ra trong các đảo của tuyến tuỵ, nên ta biết màu nâu phải ở đâu. @fig:f7-13-tissue đã cho bạn thấy một lát mô như thế trông ra sao. Cuốn sách này in lại các ghi chú của tập bản đồ. Bạn tìm các bức hình ở `https://www.proteinatlas.org/ENSG00000254647-INS/tissue/pancreas`.

::: lab lab:f7-13-one-protein-in-an-atlas (Một protein trong một tập bản đồ) {kind=data data=insulin-antibodies minutes=45 alt="Một bảng với bốn kháng thể kháng insulin theo hàng, và các cột cho con vật, cho đích, cho vết nhuộm ở tế bào đảo, cho vết nhuộm ở các tế bào tuyến khác, và cho ghi chú về bản thấm."}
Bạn cần giấy và bảng dưới đây, với các ghi chú từ Human Protein Atlas, phiên bản 26 [@hpa2026]. Không cần mẫu hay máy móc nào. Nếu có mạng, bạn có thể xem cả các lát mô.

| Kháng thể | Làm ra ở | Nhắm vào | Tế bào đảo | Tế bào tuyến khác | Bản thấm |
| --- | --- | --- | --- | --- | --- |
| HPA004932 | thỏ | một đoạn 77 gốc | cao | không phát hiện | vạch đúng kích thước, và thêm nhiều vạch |
| CAB000048 | chuột | không rõ | cao | không phát hiện | một vạch, lớn hơn dự kiến |
| CAB012098 | thỏ | một đoạn ngắn do nhà hoá học làm ra | cao | không phát hiện | một vạch, lớn hơn dự kiến |
| CAB053843 | chuột | protein từ tế bào được đưa gene vào | cao | không phát hiện | không có vạch |

Với kháng thể đầu tiên, bản thấm được làm bằng những tế bào đã được đưa gene vào. Ở tuyến tuỵ, tập bản đồ đếm được 12 197 đơn vị RNA thông tin của insulin, và ở gan là 1,9.

*Câu hỏi.* Trong bốn kháng thể, bạn tin cái nào trong một lát tuyến tuỵ, và cái nào trên bản thấm?

*Dự đoán của bạn.* Một kháng thể không cho vạch nào trên bản thấm là một kháng thể xấu. Hãy viết ra: đúng hay sai.

1. Đọc hai cột về lát mô. Ở bao nhiêu trong bốn kháng thể, màu nâu chỉ nằm trong các tế bào đảo?
2. Khi bốn kháng thể nhắm vào những đoạn khác nhau mà khớp nhau, đó là cách nào trong năm cách của mục này?
3. Chia RNA thông tin của tuyến tuỵ cho của gan. Cách nào trong năm cách dùng con số này? Bạn chờ thấy gì trong một lát gan?
4. Giờ đọc cột về bản thấm. Bạn sẽ lấy kháng thể nào cho một bản thấm, và nghi ngờ nào còn lại?
5. Nhìn lại CAB053843. Làm sao nó có thể tốt trong lát mô và mù trên bản thấm? Hãy dùng từ "mảng".
6. *Một đối chứng.* Không ghi chú nào nói về mô mất gene. Nếu có một lát như thế, câu trả lời nào của bạn sẽ chắc hơn? Câu nào vẫn như cũ?

Bảng này cũng có trong tệp `antibodies.csv` của bộ dữ liệu.
:::

::: check chk:f7-13-lab-verdict
Hãy viết một câu về CAB053843 mà một đồng nghiệp có thể dùng khi chọn kháng thể. Câu ấy phải nêu cách dùng.
:::

::: check chk:f7-13-three-repeats
Một bài báo viết: "Kết quả được khẳng định trong ba thí nghiệm độc lập", và cả ba là bản thấm với cùng một lọ. Ba lần ấy gỡ được loại lỗi nào, và không gỡ được loại nào?
:::
