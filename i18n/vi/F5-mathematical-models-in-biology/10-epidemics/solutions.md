---
title: Lời giải
source: content/F5-mathematical-models-in-biology/10-epidemics/solutions.md
source_hash: "40eb2130"
translator: agent:f5-ch10
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-10-ready
1. $\ln 2/0.25 = 2.8$ ngày.
2. Ô là một biến trạng thái, một con số mà mô hình theo dõi. Mũi tên là một dòng, lấy đi từ ô này và đưa cho ô kế tiếp.
3. Bốn ngày: thời gian nằm lại trung bình bằng một chia cho phần rời đi mỗi ngày.
4. Hàm số có giá trị lớn nhất vào ngày đó.
5. $x = e^{-2} = 0.135$.
:::

## Tự kiểm tra

::: answer chk:f5-10-next-row
Ca mới: $0.5 \times 950.6 \times 29.2/1000 = 13.9$. Khỏi bệnh: $0.25 \times 29.2 = 7.3$. Vậy $S = 936.7$, $I = 35.8$ và $R = 27.5$. Tổng là 1 000.
:::

::: answer chk:f5-10-missing-arrow
Một mũi tên từ $R$ tới $S$. Nó rời ô những người đã khỏi và đi vào ô những người cảm nhiễm.
:::

::: answer chk:f5-10-which-grows
$R_0 = 0.3/0.1 = 3$, và ngưỡng là $600/3 = 200$. Với 250 người cảm nhiễm, số người bệnh tăng. Với 150 người, nó giảm.
:::

::: answer chk:f5-10-two-ways
Ít gặp gỡ hơn, chẳng hạn nhóm nhỏ hơn hoặc lớp học đóng cửa, làm $\beta$ nhỏ đi. Người bệnh ở nhà sớm hơn thì thời gian họ lây cho người khác ngắn đi, nên $\gamma$ lớn lên. Cách nào cũng có thể đưa $\beta/\gamma$ xuống dưới 1.
:::

::: answer chk:f5-10-after-the-peak
Ở đỉnh dịch có $10000/4 = 2500$ người cảm nhiễm. 7 500 người kia đang nhiễm hoặc đã từng nhiễm. Lúc kết thúc $z = 0.98$, nên 9 800 người sẽ đã nhiễm, và ở đỉnh dịch khoảng ba phần tư số ca nhiễm đã xảy ra. Với $R_0 = 2$ thì chưa tới hai phần ba.
:::

::: answer chk:f5-10-read-the-plane
Ở đỉnh của một đường đi, $I$ không thay đổi, nên $\mathrm{d}I/\mathrm{d}t = 0$. Khi $I$ lớn hơn 0, điều này đòi $\beta S/N = \gamma$, tức là $S = N/R_0$. Đó là đường đứt nét.
:::

::: answer chk:f5-10-why-left
Trong mô hình mọi người đều như nhau. 200 người ấy cũng dễ nhiễm như những người khác. Họ còn lại vì những người bệnh đã khỏi trước khi gặp họ. *Ai* còn lại là chuyện may rủi.
:::

::: answer chk:f5-10-lab-days
Bước 2: $1559/512 = 3.0$ ngày nằm giường cho mỗi em. Bước 3: 0,68, 0,53, 0,43, 0,48, 0,29. Các hệ số nhỏ dần, và bốn trong năm hệ số nằm dưới 0,63. Dù không có một ca mới nào, mô hình cũng không thể làm vơi những chiếc giường nhanh như thế. Vậy bước 3 chống lại quy tắc rằng mỗi ngày một phần cố định khỏi bệnh: phần lớn các em nằm giường lâu gần bằng nhau.
:::

::: answer chk:f5-10-second-number
Thêm một ngày thì vẫn nằm trên cùng đường cong ấy, và hai tốc độ đã được chọn cho khớp với đường cong ấy. Con số 512 không được dùng trong phép khớp, và nó đếm một thứ khác. Một phép thử phải có khả năng thất bại.
:::

::: answer chk:f5-10-share-needed
$1 - 1/4 = 0.75$ phải có miễn dịch. $0.75/0.9 = 0.83$ phải được tiêm.
:::

::: answer chk:f5-10-not-wasted
Không phải. Ở 0,4, đường liền nằm ở 0,19, nên khoảng 19 phần trăm thị trấn bị nhiễm chứ không phải 80. Dưới ngưỡng, mỗi đoạn đường đi được đều đáng kể.
:::

::: answer chk:f5-10-mouse-or-tiger
Hai ví dụ. "Nhiễm rồi là lây ngay" ở đây là chuột: một giai đoạn thầm lặng để nguyên quy mô cuối cùng. "Không ai đổi việc mình làm" là hổ: nếu học sinh bệnh ở nhà, $R_0$ giảm, và quy mô cuối cùng giảm theo.
:::

## Nhớ lại

::: answer chk:f5-10-recall
1. $\mathrm{d}S/\mathrm{d}t = -\beta S I/N$: nhóm cảm nhiễm mất đi các ca mới. $\mathrm{d}I/\mathrm{d}t = \beta S I/N - \gamma I$: nhóm nhiễm nhận các ca mới và mất đi những người khỏi. $\mathrm{d}R/\mathrm{d}t = \gamma I$: nhóm đã khỏi nhận những người ấy.
2. $N/R_0$ người cảm nhiễm. Đưa $I$ ra ngoài hai số hạng rồi hỏi khi nào ngoặc lớn hơn 0.
3. Trung bình mỗi người tạo ra một ca mới.
4. $S$ bằng giá trị ban đầu của nó nhân với $e^{-R_0 R/N}$, và $R$ không bao giờ lớn hơn $N$.
5. Đặt một số đoán vào $1 - e^{-R_0 z}$, lấy kết quả làm số đoán tiếp theo, và dừng khi nó không đổi nữa.
6. Số nam sinh nằm giường lên nhanh và xuống nhanh, điều này cần $R_0$ gần 4, và 512 em từng mắc bệnh, điều này cần 1,66.
7. $1 - 1/5 = 0.8$.
8. Mười lần nhân đôi: hệ số 1 024.
9. Một phát biểu mà mô hình coi là đúng mà không thử. Một mũi tên vắng mặt nói rằng không ai đi bước ấy.
10. $e^{-1} = 0.37$.
:::

## Bài tập

::: answer exr:f5-10-read-boxes
1. Giai đoạn thầm lặng. 2. Không. 3. Nó nhận từ $E$ và mất sang $R$.
:::

::: solution exr:f5-10-read-boxes
$E$ chứa những người đã nhiễm mà chưa truyền bệnh được. Mũi tên đứt nét, tức ảnh hưởng lên số ca mới, chỉ đi ra từ $I$, nên không ai trong $E$ lây cho người khác.
:::

::: answer exr:f5-10-first-numbers
Năm ngày; $R_0 = 3$; 400 người; 1,7 ngày.
:::

::: solution exr:f5-10-first-numbers
$1/0.2 = 5$ và $0.6/0.2 = 3$. Ngưỡng là $1200/3 = 400$. Tốc độ lúc đầu là $0.6 - 0.2 = 0.4$ mỗi ngày, và $0.693/0.4 = 1.7$.
:::

::: answer exr:f5-10-one-step
$S = 752$, $I = 138$, $R = 110$.
:::

::: solution exr:f5-10-one-step
Ca mới: $0.5 \times 800 \times 120/1000 = 48$. Khỏi bệnh: $0.25 \times 120 = 30$. Hàng mới cộng lại bằng 1 000.
:::

::: answer exr:f5-10-true-false
1. Sai. 2. Đúng. 3. Sai. 4. Sai.
:::

::: solution exr:f5-10-true-false
1. Ở đó $S$ là $N/R_0$, và số này lớn hơn 0.
2. $I$ đứng yên khi phần được và phần mất bằng nhau.
3. Số người còn lại ít hơn $N/R_0$.
4. Mỗi ca tạo ra 0,9 ca mới, nên có vài người mắc bệnh, nhưng chuỗi lây tắt dần.
:::

::: answer exr:f5-10-units-limit
2. $I(t) = I(0)\, e^{(\beta - \gamma) t}$. Đó là phân rã khi $\gamma$ lớn hơn $\beta$.
:::

::: solution exr:f5-10-units-limit
1. Cả hai tốc độ có đơn vị $\mathrm{d}^{-1}$, nên trong $\beta/\gamma$ chúng triệt tiêu. Một chia cho $\mathrm{d}^{-1}$ là một khoảng thời gian tính bằng ngày.
2. Phương trình trở thành $\mathrm{d}I/\mathrm{d}t = (\beta - \gamma) I$, phương trình của tăng trưởng theo hàm mũ. Khi $\gamma$ lớn hơn $\beta$ thì số mũ nhỏ hơn 0, và $R_0$ nhỏ hơn 1.
:::

::: answer exr:f5-10-iterate
$z = 0.58$, và còn lại khoảng 8 300 người.
:::

::: solution exr:f5-10-iterate
0,6, 0,593, 0,589, 0,587, 0,585, và cứ thế tới 0,583. Còn lại: $0.417 \times 20000 = 8340$. Các bước nhỏ, vì đường cong và đường thẳng cắt nhau ở một góc hẹp khi $R_0$ gần 1.
:::

::: answer exr:f5-10-r-from-size
1. $R_0 = 1.28$. 2. Không.
:::

::: solution exr:f5-10-r-from-size
1. $z = 200/500 = 0.4$, và $-\ln(0.6)/0.4 = 0.511/0.4 = 1.28$.
2. Trong 200 ca, trừ ca đầu tiên, ca nào cũng bị lây từ một trong 200 người ấy. Vậy tính cả đợt dịch, trung bình một ca tạo ra ít hơn một ca mới một chút. $R_0$ đúng cho lúc đầu, trước khi số người có thể mắc vơi đi.
:::

::: answer exr:f5-10-school-start
1. 1,08 mỗi ngày, và 0,64 ngày, khoảng 15 giờ. 2. Phép khớp khởi đầu nhanh hơn.
:::

::: solution exr:f5-10-school-start
1. Hệ số là $225/3 = 75$, và $\ln 75/4 = 1.08$. Rồi $0.693/1.08 = 0.64$.
2. Tốc độ $\beta - \gamma$ chỉ đúng khi gần như mọi người còn cảm nhiễm. Tới ngày 4, nhiều em đã mắc rồi, nên trung bình của bốn ngày thấp hơn. Ngoài ra, ba em vào ngày 0 là một con số nhỏ, và thêm hay bớt một em cũng làm đổi kết quả.
:::

::: answer exr:f5-10-measles-years
1. 606 và 265 nghìn. 2. Trung bình của cả mười năm, 435 nghìn. 3. Khoảng sáu phần mười.
:::

::: solution exr:f5-10-measles-years
Năm nào cũng có trẻ sinh ra, và con sóng của một năm lẻ gom trẻ em của hai năm, nên chỉ trung bình trên cả hai loại năm mới đi theo số trẻ sinh ra. Khi ấy $435/700 = 0.62$. Con số 700 là một số tròn cho bài toán, không phải lấy từ một nguồn.
:::

::: answer exr:f5-10-half-speed
Ngày 35, 158 người, 200 người.
:::

::: solution exr:f5-10-half-speed
Cả hai tốc độ còn một nửa, nên mọi thứ mất gấp đôi thời gian và không có gì khác thay đổi. Đường đi trong mặt phẳng của $S$ và $I$ vẫn là đường ấy. Một lần chạy xác nhận ba con số.
:::

::: answer exr:f5-10-design-blood
Xét nghiệm cùng những học sinh ấy trước và sau. A: trước đó một phần ba dương tính, sau đó gần như tất cả. B: trước đó gần như không ai, sau đó hai phần ba.
:::

::: solution exr:f5-10-design-blood
Nếu bạn chỉ xét nghiệm được về sau, hãy nhìn vào những học sinh không mắc bệnh: A nói dương tính, B nói âm tính. Một kết quả chống lại cả hai là trước đó gần như không ai dương tính và sau đó gần như tất cả. Khi ấy một phần ba đã nhiễm mà không thấy mình bệnh.
:::

::: answer exr:f5-10-judge-news
Lời khẳng định ấy không công bằng: sau một tuần, điều kiện của dự báo không còn nữa.
:::

::: solution exr:f5-10-judge-news
Dự báo nói điều gì xảy ra khi không có gì thay đổi, rồi thị trấn làm $\beta$ thay đổi. Tỉ lệ 45 phần trăm hợp với một $R_0$ nhỏ hơn, nhưng nó không cho thấy việc đóng cửa là nguyên nhân: có thể một số người đã có miễn dịch. Mô hình sẽ gặp rắc rối nếu không có gì thay đổi, không ai có miễn dịch, mà vẫn chỉ có 45 phần trăm mắc bệnh.
:::

::: answer exr:f5-10-luck
$q = 1/R_0$, tức một nửa với $R_0 = 2$.
:::

::: hint exr:f5-10-luck
Hai người bệnh khởi đầu hai đợt dịch riêng, và cả hai đều phải tắt: $q \times q$. Nhân với $\beta + \gamma$ rồi chia cho $\gamma$. Một nghiệm là $q = 1$; hãy chia để bỏ nó đi. Trong trò chơi, một ca mới có xác suất 2/3: bốn mặt của một con xúc xắc.
:::

::: answer exr:f5-10-small-outbreaks
$z \approx 2(R_0 - 1)/R_0^2$: 0,165 ở 1,1 so với 0,176, và 0,5 ở 2 so với 0,80.
:::

::: hint exr:f5-10-small-outbreaks
Đặt $x = R_0 z$ vào, rồi chia cho $z$, bạn được phép làm thế vì $z$ khác 0. Ở $R_0 = 2$ thì $x$ lớn bao nhiêu, và nó còn nhỏ không?
:::

::: answer exr:f5-10-births
$S = N(\gamma + b/N)/\beta$, gần bằng $N/R_0$.
:::

::: hint exr:f5-10-births
Hãy viết phần mất của mỗi ô là $bS/N$, $bI/N$ và $bR/N$. Trong phương trình cho $I$, đưa $I$ ra ngoài và đặt ngoặc bằng 0. So $b/N$, tức một chia cho một đời người, với $\gamma$, tức một chia cho thời gian bệnh. Rồi hỏi trẻ sinh ra làm gì với $S$ khi nó nằm dưới mức này.
:::
