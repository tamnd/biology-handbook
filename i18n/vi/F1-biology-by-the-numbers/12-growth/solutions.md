---
title: Lời giải
source: content/F1-biology-by-the-numbers/12-growth/solutions.md
source_hash: 1fe02f2e
translator: agent:f1-ch12
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f1-12-ready
1. $2^{10} = 1024$, gần $10^3$, một nghìn.
2. Tăng trưởng mũ.
3. Ba lần nhân đôi trong một giờ, và $72$ trong một ngày.
4. $\qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39}$.
5. $\ln 2 \approx 0.69$.
:::

## Tự kiểm

::: answer chk:f1-12-the-question
Câu hỏi hai ngày hỏi một tế bào *E. coli*, nhân đôi tự do, sẽ mất bao lâu để lớn thành một khối tế bào nặng bằng Trái Đất. Con số chi phối nó là thời gian nhân đôi khoảng 20 phút, tức là ba lần nhân đôi một giờ.
:::

::: answer chk:f1-12-adding-vs-doubling
Vượt một khoảng cách khổng lồ cảm thấy chậm vì trí óc đếm bằng cộng, và các bước cộng bằng nhau thì đúng là mất một thời gian dài để vượt một khoảng cách rộng. Với nhân đôi cảm giác là sai, vì mỗi bước là một phép nhân phủ được nhiều chặng đường bằng tất cả những bước trước đó, nên khoảng cách tan đi trong một cú vọt chứ không phải từng bước.
:::

::: answer chk:f1-12-two-to-the-n
Một số ban đầu được nhân với $2^n$ sau $n$ lần nhân đôi. Sau 10 lần nhân đôi một tế bào thành $2^{10} = 1024$ tế bào, gần $10^3$, một nghìn. Sau 20 lần nhân đôi nó thành $2^{20} \approx 1.05 \times 10^6$, gần $10^6$, một triệu.
:::

::: answer chk:f1-12-doubling-time
Một thời gian nhân đôi là thời gian một lượng đang tăng cần để nhân đôi. Với *E. coli* trong thức ăn dồi dào nó khoảng 20 phút. Trong sáu giờ có $n = \qty{360}{min} / \qty{20}{min} = 18$ lần nhân đôi.
:::

::: answer chk:f1-12-132
Bạn chia khối lượng Trái Đất, khoảng $\qty{6e24}{kg}$, cho khối lượng một con vi khuẩn, khoảng $\qty{1e-15}{kg}$, để được một khoảng cách $6 \times 10^{39}$. Bạn đổi khoảng cách đó thành một số lần nhân đôi bằng lôgarit cơ số hai: $n = \log_2(6 \times 10^{39}) = 39.8 / 0.301 \approx 132$.
:::

::: answer chk:f1-12-44-hours
$t = 132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h}$, khoảng 1,8 ngày. Phần lớn khối lượng cuối xuất hiện ở chặng cuối vì mỗi lần nhân đôi thêm nhiều khối lượng bằng tất cả những gì đã lớn ra trước nó, nên cục tế bào vẫn bé so với Trái Đất suốt phần lớn cú leo rồi vọt lên kích thước đầy đủ trong mấy lần nhân đôi cuối.
:::

::: answer chk:f1-12-why-not
Ba giới hạn là thức ăn, chất thải và chỗ chứa. Cái có một con số rõ là thức ăn, đọc qua cái bình: một bình một lít thức ăn dồi dào giữ khoảng $10^{12}$ tế bào khi đầy, tức khoảng 40 lần nhân đôi từ một tế bào đơn độc, nên một cái bình cạn kiệt sau khoảng 40 lần nhân đôi, chứ không phải 132.
:::

::: answer chk:f1-12-logistic
Tăng trưởng thật có ba hồi: một cú lên mũ tự do khi thức ăn dồi dào, một cú bẻ khi thức ăn thưa đi và chất thải dồn lại, và một đỉnh bằng nơi sinh cân với tử. Sức chứa là con số trần mà cái bình giữ được. Đường cong logistic bám cú lên mũ lúc đầu rồi bằng phẳng lại ở sức chứa, trong khi đường cong mũ của câu hỏi mở đầu không bao giờ bằng phẳng và chạy ra vô cùng.
:::

::: answer chk:f1-12-td-and-r
$t_d = \ln 2 / r$, nên $r = \ln 2 / t_d$. Với một mẻ nuôi tế bào người với $t_d = \qty{1}{d}$, tốc độ là $r = 0.69 / \qty{1}{d} \approx \qty{0.69}{d^{-1}}$.
:::

::: answer chk:f1-12-measure
Đếm dân số ở những thời điểm bằng nhau, vẽ số đếm trên một trục lôgarit, và đọc thời gian nhân đôi như thời gian để số đếm leo lên một lần nhân đôi trên phần thẳng. Bạn đọc nó ra từ phần đầu, thẳng vì đó là nơi thức ăn và chỗ dồi dào và tăng trưởng là mũ tự do. Phần sau, bằng phẳng hơn là cú bẻ logistic, nơi các giới hạn đã bắt đầu làm chậm tăng trưởng, nên nó không còn cho thấy tốc độ tự do thật.
:::

::: answer chk:f1-12-pond
Cái ao được phủ một nửa vào ngày 29 và một phần tư vào ngày 28, vì độ phủ nhân đôi mỗi ngày, nên nó đi từ nửa tới đầy trong ngày cuối. Câu đố phơi ra ý sai thứ nhất, rằng nhân đôi là chậm: cái ao trông gần như trong suốt phần lớn tháng rồi nghẹt lại trong một hai ngày cuối.
:::

::: answer chk:f1-12-head-start
Một nghìn tế bào là khoảng $2^{10}$, nên khởi từ một nghìn thay vì một thì như khởi đã đi 10 lần nhân đôi, điều này chỉ tiết kiệm 10 trong 132 lần nhân đôi. Một khởi đầu trước đáng ít trong tăng trưởng mũ, vì số lần nhân đôi tới đích phụ thuộc vào khoảng cách phải vượt, không vào nơi bạn khởi, và ngay cả một khởi đầu trước lớn cũng chỉ là mấy lần nhân đôi.
:::

## Nhớ lại

::: answer chk:f1-12-recall
1. Với $2^n$.
2. Khoảng 20 phút trong thức ăn dồi dào, tức là ba lần nhân đôi một giờ và 72 trong một ngày.
3. Khoảng 132 lần nhân đôi, từ $2^n = \qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39}$.
4. $132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h}$, chưa đầy hai ngày.
5. Thức ăn, chất thải và chỗ chứa.
6. Khoảng 40 lần nhân đôi, vì một bình một lít giữ khoảng $10^{12} \approx 2^{40}$ tế bào.
7. $t_d = \ln 2 / r$.
8. $r = 0.69 / \qty{0.33}{h} \approx \qty{2.1}{h^{-1}}$, khoảng gấp đôi chính nó một giờ.
9. Tăng trưởng mũ không bao giờ bằng phẳng và chạy ra vô cùng; tăng trưởng logistic bám nó lúc đầu rồi bẻ về một đỉnh bằng ở sức chứa.
10. Ngày 29, vì độ phủ nhân đôi mỗi ngày và nên đi từ nửa tới đầy trong ngày cuối.
:::

## Bài tập

::: answer exr:f1-12-doublings-rule
1. Khoảng $10^3$. 2. Khoảng $10^9$. 3. 64 tế bào.
:::

::: solution exr:f1-12-doublings-rule
1. $2^{10} = 1024 \approx 10^3$.
2. $2^{30} = (2^{10})^3 \approx (10^3)^3 = 10^9$.
3. Hai giờ là $\qty{120}{min} / \qty{20}{min} = 6$ lần nhân đôi, nên $2^6 = 64$ tế bào.
:::

::: answer exr:f1-12-day-count
1. 3 lần nhân đôi. 2. 72 lần nhân đôi. 3. Khoảng $10^{22}$.
:::

::: solution exr:f1-12-day-count
1. $\qty{60}{min} / \qty{20}{min} = 3$ lần nhân đôi trong một giờ.
2. $\qty{1440}{min} / \qty{20}{min} = 72$ lần nhân đôi trong một ngày.
3. $2^{72} = (2^{10})^{7.2} \approx (10^3)^{7.2} = 10^{21.6}$, nên khoảng $5 \times 10^{21}$, gần $10^{22}$.
:::

::: answer exr:f1-12-true-false
1. Sai. 2. Sai. 3. Đúng. 4. Sai.
:::

::: solution exr:f1-12-true-false
1. Sai: một khoảng cách bốn mươi lũy thừa của mười được vượt trong khoảng 132 lần nhân đôi.
2. Sai: tăng trưởng mũ luôn gặp một trần của thức ăn, chất thải hay chỗ, và bẻ vào đường cong logistic.
3. Đúng: một hệ số cố định trong một thời gian cố định là tăng trưởng mũ, dù chậm thế nào.
4. Sai: một triệu tế bào là khoảng 20 lần nhân đôi, nên nó tiết kiệm khoảng 20 trong 132 lần nhân đôi, một phần nhỏ của thời gian, không phải nửa.
:::

::: answer exr:f1-12-ten-blocks
1. Khoảng $10^6$. 2. Khoảng $10^{12}$. 3. Khoảng 40 lần nhân đôi.
:::

::: solution exr:f1-12-ten-blocks
1. $2^{20} = (2^{10})^2 \approx (10^3)^2 = 10^6$.
2. $2^{40} = (2^{10})^4 \approx (10^3)^4 = 10^{12}$.
3. Một hệ số $10^{12}$ là bốn khối mười lần nhân đôi, nên khoảng 40 lần nhân đôi.
:::

::: answer exr:f1-12-earth-mass
1. $6 \times 10^{39}$. 2. Khoảng 132. 3. Khoảng 44 giờ, chưa đầy 2 ngày.
:::

::: solution exr:f1-12-earth-mass
1. $\qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39}$.
2. $n = \log_2(6 \times 10^{39}) = 39.8 / 0.301 \approx 132$ lần nhân đôi.
3. $132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h} \approx 1.8$ ngày.
:::

::: answer exr:f1-12-flask
1. $10^{12}$ tế bào. 2. Khoảng 40 lần nhân đôi. 3. Khoảng 13 giờ, thiếu khoảng 92 lần nhân đôi.
:::

::: solution exr:f1-12-flask
1. $\qty{1e9}{} \text{ tế bào/mL} \times \qty{1000}{mL} = 10^{12}$ tế bào.
2. $n = \log_2 10^{12} \approx 40$, vì $2^{40} \approx 10^{12}$.
3. $40 \times \qty{20}{min} = \qty{800}{min} \approx \qty{13}{h}$, tức $132 - 40 = 92$ lần nhân đôi thiếu so với Trái Đất.
:::

::: answer exr:f1-12-td-to-r
1. Khoảng $\qty{2.1}{h^{-1}}$. 2. Khoảng $\qty{0.69}{d^{-1}}$. 3. Khoảng 1,4 giờ.
:::

::: solution exr:f1-12-td-to-r
1. $r = \ln 2 / t_d = 0.69 / \qty{0.33}{h} \approx \qty{2.1}{h^{-1}}$.
2. $r = 0.69 / \qty{1}{d} \approx \qty{0.69}{d^{-1}}$.
3. $t_d = \ln 2 / r = 0.69 / \qty{0.5}{h^{-1}} \approx \qty{1.4}{h}$.
:::

::: answer exr:f1-12-r-to-td
1. Khoảng 30 phút, và khoảng 2 giờ. 2. Khoảng 4 lần. 3. Điều kiện, thức ăn và hơi ấm, là cái mà một tốc độ nghĩa được gì nếu thiếu.
:::

::: solution exr:f1-12-r-to-td
1. $t_d = 0.69 / \qty{1.4}{h^{-1}} \approx \qty{0.49}{h} \approx \qty{30}{min}$, và $t_d = 0.69 / \qty{0.35}{h^{-1}} \approx \qty{2.0}{h}$.
2. $\qty{1.4}{h^{-1}} / \qty{0.35}{h^{-1}} = 4$.
3. Tốc độ một mình là một con số trần; điều kiện cho bạn biết nó được đo trong loại thức ăn nào và ở hơi ấm nào, thiếu đó thì nó không thể được so hay dùng.
:::

::: answer exr:f1-12-pond
1. Ngày 29. 2. Ngày 28. 3. Khoảng 26 trong 30 ngày.
:::

::: solution exr:f1-12-pond
1. Độ phủ nhân đôi mỗi ngày, nên phủ một nửa thành phủ đầy trong một ngày: ngày 29.
2. Một ngày trước đó, ngày 28, độ phủ là một phần tư.
3. Độ phủ chưa tới một phần mười khi nó còn hơn khoảng 3,3 lần nhân đôi để đi, tức tới khoảng ngày 26, nên trong khoảng 26 trong 30 ngày cái ao trông được phủ chưa tới một phần mười.
:::

::: answer exr:f1-12-head-start
1. Khoảng 10 lần nhân đôi. 2. Khoảng 20 lần nhân đôi. 3. Đích phụ thuộc vào khoảng cách, không vào khởi đầu, nên mấy lần nhân đôi tiết kiệm được hầu như không dịch nó.
:::

::: solution exr:f1-12-head-start
1. $1000 \approx 2^{10}$, nên một khởi đầu trước một nghìn tế bào tiết kiệm khoảng 10 lần nhân đôi.
2. Một triệu là $10^6 \approx 2^{20}$, nên nó tiết kiệm khoảng 20 lần nhân đôi.
3. Số lần nhân đôi tới đích được đặt ra bởi khoảng cách khối lượng phải vượt, không bởi số khởi đầu, nên ngay cả một khởi đầu trước một triệu tế bào cũng chỉ bỏ được khoảng 20 trong 132 lần nhân đôi và đích tới ở gần cùng một thời điểm.
:::

::: answer exr:f1-12-smooth
1. Khoảng $4 \times 10^8$ tế bào. 2. Khoảng 8,7 lần nhân đôi, một hệ số khoảng 400. 3. Có.
:::

::: solution exr:f1-12-smooth
1. $N = \qty{1e6}{} \times e^{2 \times 3} = \qty{1e6}{} \times e^{6} \approx \qty{1e6}{} \times 403 \approx 4 \times 10^8$.
2. Số lần nhân đôi trong 3 giờ: $n = r t / \ln 2 = 6 / 0.69 \approx 8.7$, một hệ số $2^{8.7} \approx 400$, nên $\qty{1e6}{} \times 400 = 4 \times 10^8$.
3. Hai câu trả lời khớp đến một chữ số, khoảng $4 \times 10^8$, như chúng phải thế, vì hai dạng mô tả cùng một tăng trưởng.
:::

::: answer exr:f1-12-coin
1. Khoảng 5 bảng. 2. Khoảng 5 triệu bảng. 3. Mấy ngày cuối thêm nhiều hơn tất cả trước đó vì mỗi lần nhân đôi thêm nhiều bằng cả giá trị tới lúc đó.
:::

::: solution exr:f1-12-coin
1. Vào ngày 10 đồng xu đã nhân đôi 9 lần: $2^9 = 512$ xu, khoảng 5 bảng.
2. Vào ngày 30 nó đã nhân đôi 29 lần: $2^{29} \approx 5.4 \times 10^8$ xu, khoảng 5 triệu bảng.
3. Mỗi lần nhân đôi thêm nhiều bằng cả giá trị dựng ra tới lúc đó, nên một mình ngày cuối thêm khoảng nửa tổng cuối, và mấy ngày cuối thêm nhiều hơn cả tháng trước chúng.
:::

::: hint exr:f1-12-radius
Thể tích lớn theo số tế bào, và bán kính lớn theo căn bậc ba của thể tích, nên mỗi lần nhân đôi khối lượng nhân bán kính với $2^{1/3}$. Với kích thước sau 40 lần nhân đôi, tìm tổng thể tích là $2^{40}$ tế bào mỗi tế bào khoảng $\qty{1}{\micro m^3}$, rồi lấy căn bậc ba của ba phần tư của số đó trên pi.
:::

::: answer exr:f1-12-radius
1. Với $2^{1/3} \approx 1.26$. 2. Phần trong đói vì các tế bào ở đó dùng thức ăn nhanh hơn mức nó khuếch tán vào qua các lớp ngoài dày. 3. Khoảng \qty{6}{mm}, dày hơn hẳn mức khuếch tán nuôi được.
:::

::: solution exr:f1-12-radius
1. Thể tích lớn theo số tế bào, và bán kính theo căn bậc ba của thể tích, nên mỗi lần nhân đôi khối lượng nhân bán kính với $2^{1/3} \approx 1.26$.
2. Khuếch tán chỉ nuôi một lớp vỏ ngoài mỏng, khoảng $\qty{100}{\micro m}$ theo kết quả của Chương 8. Trong một quả cầu lớn hơn các tế bào ở giữa dùng thức ăn của chúng nhanh hơn mức khuếch tán mang thêm vào qua các lớp ngoài, nên phần giữa đói ngay khi thức ăn ngồi ở mép, đây là một trong các giới hạn chỗ chứa của @sec:why-it-never-happens.
3. Sau 40 lần nhân đôi thể tích là khoảng $2^{40} \times \qty{1}{\micro m^3} \approx \qty{1e12}{\micro m^3}$, nên bán kính là khoảng $(3 \times \qty{1e12}{\micro m^3} / 4\pi)^{1/3} \approx \qty{6000}{\micro m} = \qty{6}{mm}$. Đây là khoảng sáu mươi lần cái $\qty{100}{\micro m}$ mà khuếch tán nuôi được, nên cục tế bào từ lâu đã đói ở giữa của nó.
:::

::: hint exr:f1-12-doubling-time
Vẽ số đếm trên một trục lôgarit và chỉ dùng phần đầu, thẳng để đọc thời gian nhân đôi, thời gian để số đếm đi từ một giá trị bất kì lên gấp đôi giá trị đó. Giữ cả hai lọ thưa lúc khởi để chúng cho thấy cú lên tự do.
:::

::: answer exr:f1-12-doubling-time
Một kết quả mẫu: bèo tấm đếm được 4, 7, 12, 22, 40, 70 lá bèo trong sáu ngày cho một cú leo thẳng với thời gian nhân đôi khoảng 1,6 ngày, và một lọ thứ hai cho khoảng 2,1 ngày, một khoảng thật thà chừng 1,5 tới 2 ngày. Đường cong bắt đầu bẻ vào khoảng ngày 9, khi mặt nước chật, và bằng phẳng lại gần 300 lá bèo. Cú bẻ cho thấy các giới hạn của thức ăn và chỗ bắt đầu cắn, và số đếm cuối khoảng 300 lá bèo là sức chứa của cái lọ.
:::

::: hint exr:f1-12-world
Tìm hệ số tăng trưởng trước, đổi nó thành một số lần nhân đôi bằng cơ số hai, rồi chia khoảng năm cho số lần nhân đôi đó để được thời gian nhân đôi trung bình.
:::

::: answer exr:f1-12-world
1. $\qty{8e9}{} / \qty{1e9}{} = 8$.
2. $8 = 2^3$, nên khoảng 3 lần nhân đôi qua $2023 - 1800 = 223$ năm, một thời gian nhân đôi trung bình khoảng $223 / 3 \approx 74$ năm.
3. Điều này không thể tiếp tục vì Trái Đất có một sức chứa đặt ra bởi thức ăn, nước và chỗ, cùng giới hạn thức ăn của @sec:why-it-never-happens, nên tăng trưởng phải bẻ vào một đường cong logistic và bằng phẳng lại, như tốc độ đang chậm của những thập kỉ gần đây đã cho thấy.
:::
