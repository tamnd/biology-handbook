---
title: Những mẻ cấy không có gì
source: content/E1-evolution/04-where-variation-comes-from/04-cultures-with-none.md
source_hash: b9dfc028
translator: agent:e1-ch04
reviewed_by: ""
---

Trong một thí nghiệm, Luria và Delbrück nuôi 87 mẻ cấy nhỏ và thử *toàn bộ* mỗi mẻ. Ở 29 mẻ không có một tế bào nào đề kháng. Người ta dễ bỏ qua một số không, vì ở đó không có gì để nhìn. Vậy mà các số không là những số đếm có ích nhất của thí nghiệm, và lí do là một số không chỉ có một lịch sử.

Số đếm 8 có thể là tám đột biến muộn, hoặc một đột biến ba vòng trước lúc kết thúc, hoặc một hỗn hợp. Bạn không thể biết từ số đếm. Số đếm 0 có một nghĩa duy nhất: không có đột biến nào xảy ra trong mẻ cấy đó. Vậy tỉ lệ các số không cho bạn biết về đột biến, không bị các gia đình làm rối.

Hãy nói bằng lời trước. Giả sử trung bình một mẻ cấy có một đột biến. Điều đó không có nghĩa là mỗi mẻ cấy có một. Các đột biến rơi vào các mẻ cấy một cách tình cờ, nên vài mẻ nhận hai hoặc ba, và vài mẻ không nhận gì. Tỉ lệ mẻ không nhận gì chỉ phụ thuộc vào trung bình. Trung bình càng lớn, tỉ lệ ấy càng nhỏ.

Bây giờ hãy tìm tỉ lệ đó. Gọi $N$ là số tế bào và $m$ là số đột biến trung bình trong một mẻ cấy. Chia đều cho $N$ tế bào, đó là xác suất $m/N$ cho mỗi tế bào. Khi ấy một tế bào *không* có đột biến với xác suất $1 - m/N$. Để một mẻ cấy không có đột biến nào, cả $N$ tế bào đều phải không có, nên hãy nhân xác suất ấy $N$ lần.

::: proposition prop:e1-04-no-mutant (Tỉ lệ mẻ cấy không có tế bào đột biến)
Cho mỗi tế bào trong $N$ tế bào đột biến với xác suất $m/N$, trong đó $0 \le m \le N$, và không tế bào nào ảnh hưởng đến tế bào khác. Khi đó xác suất để mẻ cấy không có tế bào đột biến nào là
$$ \left(1 - \frac{m}{N}\right)^{N}, $$
và xác suất này tiến tới $e^{-m}$ khi $N$ tăng còn $m$ giữ nguyên.
:::

::: proof
Một tế bào không có đột biến với xác suất $1 - m/N$. Không tế bào nào ảnh hưởng đến tế bào khác, nên xác suất cho cả $N$ tế bào là tích của $N$ thừa số bằng nhau, tức là $(1 - m/N)^N$. Để tìm giới hạn, hãy lấy logarit: $N \ln(1 - m/N)$. Với một số $x$ nhỏ, $\ln(1 - x)$ gần bằng $-x$, và sai số có cỡ $x^2$. Đặt $x = m/N$. Logarit khi đó gần bằng $-N \cdot m/N = -m$, với sai số cỡ $m^2/N$, và sai số này tiến tới 0 khi $N$ tăng. Vậy xác suất tiến tới $e^{-m}$.
:::

::: lean prop:e1-04-no-mutant
:::

Số $e$ xấp xỉ 2,718. Hãy thử công thức với $m = 1$. Với 4 tế bào, $(3/4)^4 = 0.316$. Với 100 tế bào, $(0.99)^{100} = 0.366$. Ở giới hạn, $e^{-1} = 0.368$. Các mẻ cấy thật có hàng trăm triệu tế bào, nên giới hạn tốt ngang với giá trị chính xác. Một mẻ cấy có trung bình một đột biến sẽ không có tế bào đột biến nào trong 37 trường hợp trên 100.

Mệnh đề tính một xác suất cho mỗi tế bào. Trong một mẻ cấy đang sinh trưởng, các xác suất thuộc về các lần phân chia. Để tạo ra $N$ tế bào từ một tế bào cần $N - 1$ lần phân chia, vì mỗi lần phân chia thêm một tế bào. Với một mẻ cấy lớn, $N - 1$ và $N$ là như nhau cho mục đích của chúng ta, nên công thức cũng đúng cho một mẻ cấy đang sinh trưởng.

Hãy đọc công thức theo chiều ngược lại, và nó trở thành một dụng cụ đo. Bạn đếm tỉ lệ các số không, và @fig:e1-04-zero-class cho bạn $m$.

::: figure fig:e1-04-zero-class {fig=e1-04-zero-class width=0.9 alt="Một đường cong đi xuống. Trục ngang là số đột biến trung bình trong một mẻ cấy, từ 0 đến 4. Trục đứng là tỉ lệ mẻ cấy không có tế bào đột biến, từ 0 đến 1. Đường cong bắt đầu ở 1, đi qua 0,37 khi trung bình là 1, và xuống gần 0,02 khi trung bình là 4. Một đường đứt nét đi từ 0,33 trên trục đứng ngang sang đường cong, rồi đi xuống 1,10 trên trục ngang; một điểm bằng màu nhấn trên đường cong đánh dấu 29 trong 87 mẻ cấy."}
Tỉ lệ mẻ cấy không có tế bào đột biến giảm theo $e^{-m}$ khi số đột biến trung bình $m$ tăng. Hãy vào từ bên trái với tỉ lệ bạn đã đếm, đi ngang sang đường cong, và đọc $m$ ở bên dưới. Thí nghiệm với 87 mẻ cấy có 29 mẻ không có gì, nên $m$ là 1,10 [@luria1943].
:::

::: example ex:e1-04-read-m (Đọc tần số đột biến từ các số không)
Trong 29 trên 87 mẻ cấy không có tế bào nào đề kháng, và mỗi mẻ cấy có khoảng $2.4 \times 10^8$ tế bào. Đột biến xảy ra thường xuyên đến mức nào?

Tỉ lệ mẻ không có gì là $29/87 = 0.333$. Trên đường cong của @fig:e1-04-zero-class, tỉ lệ 0,333 nằm phía trên 1,10. Công thức cho cùng kết quả: $m = -\ln(0.333) = 1.10$. Vậy trung bình một mẻ cấy có 1,10 đột biến, và con số nhỏ này trải ra trên $2.4 \times 10^8$ lần phân chia:
$$ \frac{1.10}{2.4 \times 10^8} = 4.6 \times 10^{-9}. $$
Cứ khoảng 200 triệu lần phân chia thì có một lần một tế bào mẫn cảm sinh ra một tế bào đề kháng. Bài báo tính trên mỗi tế bào và mỗi chu kì phân chia, cách tính hơi khác khi các tế bào phân chia vào những lúc khác nhau, và nó in ra $3.2 \times 10^{-9}$.
:::

Hãy để ý điều vừa được làm ở đây. Không ai nhìn thấy một đột biến, và không ai nhìn thấy một tế bào đột biến trước phép thử. Từ việc đếm những đĩa *trống* mà có được tần số của một sự kiện xảy ra một lần trong vài trăm triệu lần phân chia. Các phương pháp thuộc họ này vẫn được dùng để đo [[mutation-rate|tần số đột biến]] ở vi khuẩn, và Tập B3 biến chúng thành một công cụ, [[fluctuation-test>|phép thử dao động]].

Các số không còn kiểm tra thuyết tiếp xúc thêm một lần nữa. Theo thuyết ấy, mỗi tế bào đề kháng là một sự kiện riêng, nên $m$ sẽ là số tế bào đề kháng trung bình. Trong thí nghiệm với 87 mẻ cấy, trung bình đó là 28,6. Tỉ lệ mẻ cấy không có gì sẽ là $e^{-28.6}$, tức khoảng 4 phần mười triệu triệu. Thí nghiệm có 29 trong 87.

## Làm trong máy tính

Bạn có thể nuôi hai mươi nghìn mẻ cấy trong một giây nếu chúng làm bằng con số. Mô phỏng của chương này làm điều đó cho cả hai thuyết, và @fig:e1-04-sim-spread cho thấy kết quả của nó.

::: simulation sim:e1-04-luria-delbruck (Hai thế giới có cùng trung bình) {sim=luria-delbruck}
Chương trình `luria-delbruck` nuôi các mẻ cấy theo hai cách. Trong thế giới sinh trưởng, một mẻ cấy bắt đầu từ một tế bào mẫn cảm và nhân đôi 27 lần, thành khoảng 134 triệu tế bào. Ở mỗi lần phân chia có một xác suất nhỏ để một trong hai tế bào mới là tế bào đề kháng, và trung bình là một đột biến mỗi mẻ cấy. Trong thế giới tiếp xúc, không tế bào nào đề kháng cho đến khi phage đến, và khi ấy mỗi tế bào có cùng một xác suất nhỏ. Chương trình đặt xác suất đó theo trung bình của các mẻ cấy đã nuôi, nên hai thế giới có cùng trung bình. Chỉ độ phân tán mới phân biệt được chúng.

Nó kiểm tra mệnh đề. Trong 20 000 mẻ cấy mô phỏng của thế giới sinh trưởng, tỉ lệ 0,3678 không có tế bào đột biến nào, và $e^{-1} = 0.3679$. Trong thế giới tiếp xúc tỉ lệ ấy là 0. Tỉ số phương sai trên trung bình là 0,98 với tiếp xúc và hơn 20 000 với sinh trưởng, nơi có một mẻ cấy chứa 65 536 tế bào đề kháng.

Chương trình bỏ qua nhiều điều. Các tế bào của nó đều phân chia cùng một lúc. Một tế bào đề kháng sinh trưởng nhanh ngang một tế bào mẫn cảm và không bao giờ đổi ngược lại, và mỗi tế bào đề kháng đều được thấy trên đĩa.

Hãy thay đổi nó. Đặt số đột biến trung bình thành 0,3 bằng `-m 0.3`, và tiên đoán tỉ lệ các số không trước khi bạn chạy. Rồi đặt `-doublings 10` và xem điều gì xảy ra với gia đình lớn nhất.
:::

::: figure fig:e1-04-sim-spread {fig=e1-04-sim-spread width=1 alt="Hai biểu đồ cột của các mẻ cấy mô phỏng có cùng thang đứng, tỉ lệ mẻ cấy từ 0 đến 0,8. Trục ngang là số tế bào đề kháng theo các lớp có bề rộng tăng gấp đôi: 0, 1, 2 đến 3, 4 đến 7, 8 đến 15, 16 đến 31, 32 đến 63, 64 đến 127, và 128 trở lên. Biểu đồ bên trái, tiếp xúc, có mọi cột trong các lớp từ 2 đến 31, cột cao nhất ở lớp 8 đến 15, và không có cột ở 0. Biểu đồ bên phải, sinh trưởng, có cột cao nhất ở 0, gần 0,37, rồi các cột thấp dần về bên phải và kéo tới lớp cuối cùng."}
Số đếm mô phỏng của 20 000 mẻ cấy trong mỗi thế giới, với cùng trung bình khoảng 11 tế bào đề kháng. Khi tiếp xúc, gần như mọi mẻ cấy nằm gần trung bình. Khi đột biến xảy ra lúc sinh trưởng, hơn một phần ba không có gì, và một cái đuôi mảnh kéo rất xa về bên phải. Các lớp tăng gấp đôi bề rộng từ trái sang phải.
:::

Hãy so sánh các số đếm mô phỏng với các số đếm thật của @fig:e1-04-real-counts. Các mẻ cấy thật trông giống thế giới sinh trưởng: nhiều số không, vài số đếm nhỏ, và một ít nằm xa hẳn ra. Một mô phỏng không phải là bằng chứng về vi khuẩn, vì nó làm điều bạn bảo nó làm. Nó có ích ở chỗ cho thấy mỗi thuyết *sẽ* tạo ra cái gì, để bạn biết cần tìm gì.

::: check chk:e1-04-why-zero
Vì sao một mẻ cấy có 0 tế bào đề kháng cho bạn biết nhiều hơn về số đột biến so với một mẻ cấy có 8?
:::

::: check chk:e1-04-thirty-of-hundred
Trong 100 mẻ cấy, 37 mẻ không có tế bào đột biến nào. Trung bình một mẻ cấy có khoảng bao nhiêu đột biến? Con số ấy sẽ là bao nhiêu nếu chỉ 5 mẻ không có?
:::

::: check chk:e1-04-contact-zeros
Trong thế giới tiếp xúc của mô phỏng, vì sao không mẻ cấy nào có số đếm 0, dù tính đề kháng ở đó cũng hiếm?
:::
