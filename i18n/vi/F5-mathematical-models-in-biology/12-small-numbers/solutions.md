---
title: Lời giải
source: content/F5-mathematical-models-in-biology/12-small-numbers/solutions.md
source_hash: "f69654fa"
translator: agent:f5-ch12
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-12-ready
1. Ở nơi lượng mất đi bằng lượng tạo ra: tại số lượng được tạo ra trong một đơn vị thời gian chia cho tốc độ mất của mỗi cái.
2. Trung bình cho biết các số đếm nằm ở đâu, và độ lệch chuẩn cho biết một số đếm điển hình cách trung bình bao xa.
3. Một tỉ lệ $e^{-1}$, khoảng 0,37.
4. Nhân các xác suất: $1/2 \times 1/2 = 1/4$.
5. Mọi thứ mà câu hỏi không cần đến. Lỗi là khi không nói ra điều đã bỏ qua.
:::

## Tự kiểm

::: answer chk:f5-12-one-colour
Độ nhiễu được chia ra thế nào. Tổng 0,37 có thể đến từ cả tế bào, từ may rủi ở gene, hoặc từ cả hai. Cần có màu thứ hai trong cùng một tế bào mới phân biệt được.
:::

::: answer chk:f5-12-equal-cells
Trên đường chéo, trải dài dọc theo nó. Phần riêng gần bằng không, vì hai gene khớp nhau trong mỗi tế bào.
:::

::: answer chk:f5-12-chance-of-a-minute
"Tốc độ nhân với thời gian" chỉ là một xác suất khi thời gian ngắn. Trong 5 phút, *số kì vọng* của RNA thông tin là 2, và xác suất tạo ra ít nhất một cái là $1 - e^{-2} = 0.86$.
:::

::: answer chk:f5-12-at-rest-but-moving
Có lẽ là không. Số đếm nhảy suốt. "Ổn định" nói về cả đám đông: tỉ lệ tế bào có mỗi số đếm không còn thay đổi.
:::

::: answer chk:f5-12-hundred-times
Cả hai đều 10 lần. Độ lệch chuẩn tăng từ 2 lên 20, và độ tản tương đối giảm từ 0,5 xuống 0,05.
:::

::: answer chk:f5-12-zero-rate
Mỗi bước là một bước xuống: 3, 2, 1, 0. Khi đó tổng tốc độ bằng 0, và bước 1 dừng lần chạy. Không có phép kiểm tra này, chương trình sẽ chia cho số không.
:::

::: answer chk:f5-12-equal-rates
Theo công thức, cả hai quần thể một ngày nào đó chắc chắn tuyệt chủng. Với 5 con vật, điều đó có thể xảy ra trong vài đời. Với 5 000 con, nó cần lâu đến mức hoả hoạn, bệnh tật hay sự thay đổi của nơi sống quan trọng hơn.
:::

::: answer chk:f5-12-two-islands
Theo công thức, hai kế hoạch ngang nhau: $q^{10}$ trên một đảo, và $q^5 \times q^5 = q^{10}$ trên hai đảo. Công thức bỏ qua loại may rủi mà mọi con chim trên một đảo cùng chịu. Một trận cháy sẽ chấm dứt kế hoạch thứ nhất, nhưng chỉ một nửa của kế hoạch thứ hai. Vậy hai đảo an toàn hơn, miễn là năm con chim tìm được bạn tình.
:::

::: answer chk:f5-12-lab-visitor
Trung bình của sáu đàn là $40/6 = 6.7$. Mọi hạt đậu dùng cùng một loại đồng xu. Các đàn không may không còn ở đó để được đếm.
:::

::: answer chk:f5-12-mean-of-jackpots
Không mẻ nào. Các số đếm nằm từ 0 đến 6, hoặc từ 35 trở lên, nên trung bình không mô tả mẻ cấy nào.
:::

::: answer chk:f5-12-recall
1. Sự thay đổi của một con số do may rủi của từng lần sinh và từng lần chết, khi mọi cá thể có cùng các xác suất.
2. Xác suất là $k\,dt$ cho một bước lên và $g\,n\,dt$ cho một bước xuống.
3. Chúng bằng nhau.
4. Một tỉ lệ $e^{-m}$, với $m$ là trung bình.
5. Khi nào có bước tiếp theo, và đó là bước nào.
6. Như $d/b$ luỹ thừa số cá thể lúc đầu, nếu $b$ lớn hơn $d$.
7. Hai màu cùng thay đổi khi cả tế bào khác nhau, và mỗi màu thay đổi riêng khi từng gene có may rủi của nó.
8. Một thể đột biến sớm có thời gian để tăng gấp đôi nhiều lần, và các đột biến sớm thì hiếm.
9. Ở nơi số lượng tạo ra trong một đơn vị thời gian bằng số lượng mất đi trong đó.
10. Một đại lượng thay đổi nhanh đến mức nào, khi biết lượng đang có lúc này.
11. Tốc độ tăng trưởng trên mỗi cá thể giảm, và ở giới hạn trên nó bằng không.
:::

## Bài toán

::: answer exr:f5-12-one-row
3 RNA thông tin; 1,6 trong một phút; 0,375; 0,625 phút.
:::

::: solution exr:f5-12-one-row
1. $m = k/g = 0.6/0.2 = 3$.
2. $a = 0.6 + 0.2 \times 5 = 1.6$ trong một phút.
3. $0.6/1.6 = 0.375$. Số đếm cao hơn trung bình, nên một bước xuống dễ xảy ra hơn.
4. $1/1.6 = 0.625$ phút, khoảng 38 giây.
:::

::: answer exr:f5-12-empty-cells
0,050; 0,224; khoảng 50 000; câu ấy chỉ đúng về trung bình.
:::

::: solution exr:f5-12-empty-cells
1. $e^{-3} = 0.050$.
2. $p(3) = 3^3/3! \times e^{-3} = 4.5 \times 0.0498 = 0.224$.
3. $0.0498 \times 1{,}000{,}000$ là khoảng 50 000 tế bào.
4. Nó đúng với phần lớn tế bào ở một thời điểm. Hàng nghìn tế bào khác không có protein ức chế, và ở đó gene mở.
:::

::: answer exr:f5-12-read-the-dots
Các gene đều đặn; 98 và 9,2; khoảng 3,3.
:::

::: solution exr:f5-12-read-the-dots
1. Các chấm đặc, *MDN1*, *PRP8* và *KAP104*, nằm gần 1.
2. Phương sai là $9.9^2 = 98$, và $98/10.6 = 9.2$.
3. Phương sai sẽ là 10,6 và độ lệch chuẩn là $\sqrt{10.6} = 3.3$, một phần ba của giá trị đo được.
:::

::: answer exr:f5-12-which-model
Trơn; ngẫu nhiên; ngẫu nhiên; trơn.
:::

::: solution exr:f5-12-which-model
1. Một thìa đường có hơn $10^{21}$ phân tử, và may rủi của chúng bù trừ nhau.
2. Với 7 con vật, mỗi lần sinh và mỗi lần chết đều đáng kể, và số không ở rất gần.
3. Một khách đi đường có thể không lây cho ai, lây cho một người hoặc vài người, và chuỗi lây có thể tự chấm dứt.
4. Con số trong cả thị trấn là lớn. Với một con phố thì vẫn là chuyện may rủi.
:::

::: answer exr:f5-12-same-steps
Phương pháp phải cho hai lịch sử khác nhau. Hãy thử nó trên một trường hợp đã biết đáp án.
:::

::: solution exr:f5-12-same-steps
Mỗi lần, phương pháp rút ra một lịch sử có thể có. Các lần chạy giống nhau mới là dấu hiệu của lỗi, trừ khi cùng các số ngẫu nhiên được dùng lại. Để thử, hãy chạy nhiều tế bào với $k$ và $g$ không đổi cho đến khi ổn định. Cả trung bình và phương sai phải đến gần $k/g$.
:::

::: answer exr:f5-12-play-three-rounds
Thời gian 0,69, 3,91 và 4,14 năm; số đếm 1, 2 và 1; phần của sinh 0,6.
:::

::: solution exr:f5-12-play-three-rounds
1. Tổng tốc độ là $0.3\,n + 0.2\,n = 0.5\,n$. Các thời gian được cộng trước khi làm tròn.

| Số con cái | Tổng tốc độ | Chờ (năm) | Thời gian (năm) | Bước |
| --- | --- | --- | --- | --- |
| 2 | 1,0 | 0,69 | 0,69 | chết, còn 1 |
| 1 | 0,5 | 3,22 | 3,91 | sinh, thành 2 |
| 2 | 1,0 | 0,22 | 4,14 | chết, còn 1 |

2. $0.3\,n/(0.5\,n) = 0.6$. Số đếm triệt tiêu.
3. Với 0 con cái. Phương pháp dừng lại, và đàn đã mất.
:::

::: answer exr:f5-12-founders-needed
0,67; 12 con cái; 67 con cái; loại không may mà mọi con chim cùng chịu.
:::

::: solution exr:f5-12-founders-needed
1. $q = 0.20/0.30 = 0.67$.
2. Ta cần $0.667^{n_0} < 0.01$, nên $n_0 > \ln 0.01/\ln 0.667 = 11.4$. Đó là 12 con cái.
3. $q = 0.28/0.30 = 0.933$, và $\ln 0.01/\ln 0.933 = 66.7$. Đó là 67 con cái.
4. Một cơn bão hay một bệnh đến với mọi con chim cùng lúc. Công thức cũng coi như mỗi con cái đều tìm được bạn tình.
:::

::: answer exr:f5-12-balance-of-noise
Tổng 0,41 và 0,117; phần riêng chiếm 0,36 và 0,29 của bình phương; chờ đợi 0,044.
:::

::: solution exr:f5-12-balance-of-noise
1. $\sqrt{0.25^2 + 0.33^2} = 0.41$ và $\sqrt{0.063^2 + 0.098^2} = 0.117$.
2. $0.0625/0.1714 = 0.36$ và $0.0040/0.0136 = 0.29$.
3. $0.25/\sqrt{33} = 0.044$. Phần đo được giảm ít hơn. Lượng protein không nhất thiết tăng cùng nhịp với số sự kiện độc lập, vì mỗi RNA thông tin được đọc nhiều lần và RNA thông tin có thể đến theo từng đợt.
:::

::: answer exr:f5-12-wait-and-see
0,5, 0,83 và 0,96. Cuối cùng xác suất là 1, trong khi trung bình giữ nguyên.
:::

::: solution exr:f5-12-wait-and-see
1. Trong khoảng ngắn đầu tiên $dt$, cá thể chết với xác suất $b\,dt$. Với xác suất $b\,dt$ có hai dòng dõi, và cả hai chấm dứt với xác suất $q^2$. Nếu không, xác suất vẫn là $q$. Vậy xác suất mới là $b\,dt + b\,dt\,q^2 + (1 - 2b\,dt)\,q$, và nó khác $q$ một lượng $b\,dt\,(1 - 2q + q^2)$. Chia cho $dt$.
2. Tại $t = 0$ nó bằng 0. Đạo hàm của nó là $b/(1 + bt)^2$. Và $1 - q = 1/(1 + bt)$, nên $b\,(1 - q)^2$ cũng bằng như thế.
3. $b t$ là 1, 5 và 25, nên $q$ là $1/2 = 0.5$, $5/6 = 0.83$ và $25/26 = 0.96$.
4. Xác suất tiến đến 1, và trung bình vẫn là 1. Khi đó vài dòng dõi còn lại rất đông.
:::

::: answer exr:f5-12-judge-the-headline
Trung bình của các trường nhỏ tản ra nhiều hơn và chiếm cả hai đầu của danh sách.
:::

::: solution exr:f5-12-judge-the-headline
1. Độ tản của một trung bình giảm theo căn bậc hai của số học sinh. Vì thế một trường nhỏ ở xa mức giữa hơn do may rủi, theo cả hai hướng.
2. So sánh trung bình của *mọi* trường nhỏ với trung bình của mọi trường lớn. Hoặc xem năm sau chính các trường nhỏ ấy có còn đứng đầu không.
3. Trong bài thực hành: ai chỉ nhìn đàn lớn nhất sẽ khen các hạt đậu của nó.
:::

::: answer exr:f5-12-design-two-colours
Hai màu nằm sau hai bản sao của một promoter; các chấm nằm trên đường chéo; chụp cùng một tế bào hai lần.
:::

::: solution exr:f5-12-design-two-colours
1. Đặt gene của mỗi màu sau một bản sao promoter của gene đang xét. Đo cả hai màu trong từng tế bào, ở vài trăm tế bào của một lá.
2. Hai màu cùng tăng và cùng giảm, nên các chấm nằm dọc theo đường chéo.
3. Chụp cùng những tế bào ấy hai lần với cùng một màu. Mọi bề ngang của đám mây ấy là do máy ảnh. Một cây không có hai gene cho thấy lá tự phát sáng bao nhiêu.
:::

::: answer exr:f5-12-samples-and-cultures
Bảng A: 4, 1,7 và 0,43. Bảng B: 4, 54 và 13,5, với các chùm.
:::

::: solution exr:f5-12-samples-and-cultures
1. Cả hai bảng có trung bình 4. Bình phương của các khoảng cách cộng lại được 12 và 378, nên các phương sai là $12/7 = 1.7$ và $378/7 = 54$. Các tỉ số là 0,43 và 13,5.
2. Bảng A. Với chỉ tám số đếm, một tỉ số 0,43 thỉnh thoảng vẫn xuất hiện do may rủi.
3. Một cây mẹ có một bản sao gene đã thay đổi truyền nó cho nhiều hạt của mình. Các cây mầm từ một quả không độc lập với nhau.
:::

::: hint exr:f5-12-bursts
Các đợt thêm trung bình $k B$ trong một đơn vị thời gian. Với bình phương, hãy nhân mỗi thay đổi với tốc độ của nó rồi lấy trung bình.
:::

::: answer exr:f5-12-bursts
1. $d\langle n \rangle/dt = k B - g\langle n \rangle$, nên khi ổn định $\langle n \rangle = k B/g$.
2. $d\langle n^2 \rangle/dt = k\,(2 B \langle n \rangle + B^2) + g\,(\langle n \rangle - 2 \langle n^2 \rangle)$.
3. Đặt vế này bằng không, với $M$ là trung bình và $k B/g = M$. Khi đó $\langle n^2 \rangle = M^2 + M B/2 + M/2$, nên phương sai là $M\,(B + 1)/2$. Với $B = 1$, tỉ số là 1, trường hợp Poisson.
4. Tỉ số 40 cho $B = 79$. Các đợt thật có kích thước khác nhau, và cả tế bào cũng khác nhau. Cả hai điều làm tỉ số lớn hơn.
:::

::: hint exr:f5-12-upper-limit
Từ 2 con cái, bước duy nhất là một lần chết, và thời gian chờ trung bình là một chia cho tốc độ của nó. Từ 1 con cái, trước hết hãy chờ một bước bất kì, rồi đi tiếp từ nơi bước ấy dẫn đến.
:::

::: answer exr:f5-12-upper-limit
1. Với 2 con cái, tổng tốc độ là $2d$, nên thời gian chờ trung bình là $1/(2d)$. Sau đó còn 1 con cái.
2. $T_1 = 1/(b+d) + b\,T_2/(b+d)$. Thay $T_2$ vào và giải: $T_1 = 1/d + b/(2 d^2)$, và $T_2 = T_1 + 1/(2d)$.
3. $T_1 = 4.26 + 2.58 = 6.8$ năm.
4. Khi có giới hạn, đàn chắc chắn chấm dứt. Với chỗ cho 100 con, thời gian trung bình là hàng chục triệu năm theo các tốc độ này, nên một năm xấu cho mọi con chim dễ là dấu chấm hết hơn nhiều.
:::

::: hint exr:f5-12-project-program
Hãy chạy từng tế bào một, và lấy số đếm đang có khi đồng hồ vượt qua 60 phút.
:::

::: answer exr:f5-12-project-program
1. Các cột tạo thành một ngọn đồi có đỉnh ở 3 và 4.
2. Trung bình và phương sai đều gần 4, lệch trong khoảng 0,2 và 0,4. Tỉ lệ tế bào trống gần 0,018.
3. Không. Phương sai giảm còn khoảng một nửa trung bình, gần 2,0 với trung bình gần 3,7. Sự mất đi tăng nhanh hơn số đếm và kéo các số đếm cao xuống sớm hơn.
4. Chúng nêu tên và phiên bản của chương trình, các tốc độ cùng giá trị ban đầu và thời gian, và con số khởi động các số ngẫu nhiên.
:::
