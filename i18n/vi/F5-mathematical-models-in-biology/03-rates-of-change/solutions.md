---
title: Lời giải
source: content/F5-mathematical-models-in-biology/03-rates-of-change/solutions.md
source_hash: "7de33810"
translator: agent:f5-ch03
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-03-ready
1. Biến trạng thái thay đổi theo thời gian bên trong mô hình, chẳng hạn số cá. Tham số giữ nguyên khi mô hình chạy, chẳng hạn phần cá chết mỗi tuần.
2. $200 \times 1.1 \times 1.1 = 242$ con bọ.
3. Mười lăm ngày là ba lần nhân đôi, nên số cây gấp $2^3 = 8$ lần.
4. Đó là thời gian để lượng chất giảm còn một nửa. Trong phản ứng bậc một, nó không phụ thuộc vào lượng ban đầu.
5. Đạo hàm của $e^{3t}$ là $3\,e^{3t}$. Logarit tự nhiên $\ln x$ có đạo hàm $1/x$.
:::

## Tự kiểm tra

::: answer chk:f5-03-rate-now
Tốc độ 10 cây mỗi ngày là đúng cho trưa nay. Đám lục bình lớn lên thì tốc độ cũng lớn theo, nên con số thật lớn hơn: khoảng 10,5 cây mới.
:::

::: answer chk:f5-03-read-aloud
Mỗi tuần có năm con ốc từ ngoài vào, mỗi con đang có thêm 0,2 ốc con, và mỗi con mất đi với tốc độ 0,3. Ba dòng là đi vào, sinh ra và mất đi.
:::

::: answer chk:f5-03-two-half-lives
25 phần trăm, 12,5 phần trăm và 71 phần trăm. Hai lần ba giờ phải cho một nửa, nên phần còn lại sau ba giờ là $1/\sqrt{2} = 0.707$. Trong ba giờ đầu mất nhiều hơn trong ba giờ sau, vì lúc đầu đang có nhiều hơn.
:::

::: answer chk:f5-03-which-paper
Theo lượng bằng nhau. Trên giấy logarit, đường ấy cong xuống, càng lúc càng dốc.
:::

::: answer chk:f5-03-rest-by-hand
Thời gian lưu trung bình là hai phần ba giờ, nên có $30 \times 2/3 = 20$ người.
:::

::: answer chk:f5-03-gap-not-temperature
Độ lệch là $5 - 25 = -20$ độ. Với độ lệch âm, vế phải dương, nên nước ấm lên, lúc đầu nhanh rồi chậm dần. Độ lệch tiến về không từ phía dưới.
:::

::: answer chk:f5-03-find-the-fault
Chỉ có (b): $k/g$ có đơn vị là con, và $g\,t$ là một số thuần tuý. Trong (a), "mỗi giờ" bị trừ khỏi "con mỗi giờ". Trong (c), số mũ là một thời gian.
:::

::: answer chk:f5-03-follow-fast
Còn lại phần $2^{-10/43} = 0.85$, dù việc tạo ra đã dừng hẳn. Tế bào sẽ cần một protein có thời gian bán huỷ nhiều nhất là 10 phút, hoặc một cách phá protein này khi có tín hiệu.
:::

::: answer chk:f5-03-which-idea
Đó là ý cho rằng sau hai lần thời gian bán huỷ thì mất hết. Câu đúng là: "Sau bốn ngày, trong sông vẫn còn một phần tư chất ấy, nếu nó mất đi theo những phần bằng nhau và không có thêm chất nào vào."
:::

::: answer chk:f5-03-recall
1. Trong mỗi đơn vị thời gian có $k$ cái đi vào, và những cái đang có ra đi với tốc độ $g$ cho mỗi cái.
2. Tỉ số giữa lượng thay đổi và thời gian của bước ổn định ở một giá trị.
3. Đạo hàm của $\ln(c/c_0)$ là $-g$, một hằng số.
4. $g$ quyết định. $k$ lớn hơn thì nâng mức lên và để nguyên thời gian.
5. Độ lệch giữa nhiệt độ của nó và nhiệt độ phòng.
6. Một thừa số không có đơn vị bị thiếu, một dấu sai, và một câu chuyện sai.
7. Thời gian lưu trung bình, gấp 1,44 lần.
8. Cái gì đi vào mô hình, nó bỏ qua cái gì, và nó trả lời câu hỏi nào.
9. Nhân con số trước đó với hệ số tăng trưởng.
10. Quy tắc coi mọi lần sinh trong một năm là một sự kiện, và với mỗi năm một lứa thì đúng là như vậy.
:::

## Bài tập

::: answer exr:f5-03-words-to-terms
1. $dx/dt = 40 - x/3$. 2. $dN/dt = r N - g N$. 3. $dx/dt = -25$.
:::

::: solution exr:f5-03-words-to-terms
1. Ở đây $x$ là số ổ bánh và $t$ tính bằng giờ.
2. $N$ là số vi khuẩn, $r$ là tốc độ phân chia và $g$ là tốc độ chết, cả hai tính cho mỗi con.
3. Ở đây $x$ là số hộp và $t$ tính bằng ngày. Phương trình đúng chừng nào còn hộp.
:::

::: answer exr:f5-03-read-half-life
Có. Thời gian bán huỷ khoảng 6 giờ. Định luật cho 9,5 mg/L ở giờ 0.
:::

::: solution exr:f5-03-read-half-life
Từ mỗi giá trị tới giá trị kế tiếp, thừa số là 0,80; 0,79; 0,82 và 0,77, như nhau trong phạm vi làm tròn. Tốc độ là $g = \ln(6.0/2.4)/8 = 0.115$ mỗi giờ, và thời gian bán huỷ là $0.693/0.115 = 6.0$ giờ. Lùi lại bốn giờ thì được $6.0 \times e^{0.115 \times 4} = 9.5$ mg/L. Đừng tin con số ấy: trong những giờ đầu, chất này có thể vẫn đang đi từ ruột vào máu.
:::

::: answer exr:f5-03-spot-the-unit
$r$ là mỗi tuần và $m$ là con cá mỗi tuần. Giá trị đúng là 0,14 mỗi tuần.
:::

::: solution exr:f5-03-spot-the-unit
Mỗi số hạng phải là con cá mỗi tuần. Số hạng $r N$ là $r$ nhân với số cá, nên $r$ là mỗi tuần, và $0.02 \times 7 = 0.14$. Với 0,02 thì cái ao của mô hình tăng chậm hơn bảy lần.
:::

::: answer exr:f5-03-reading-room
Khoảng 3 giờ, nếu số người đọc đang ở mức cân bằng.
:::

::: solution exr:f5-03-reading-room
Con số ở mức cân bằng là số người vào mỗi giờ nhân với thời gian lưu trung bình, nên thời gian lưu trung bình là $90/30 = 3$ giờ. Ngay sau giờ mở cửa, con số chưa ở mức cân bằng.
:::

::: answer exr:f5-03-shrinking-steps
1. 0, 25 và 32,8 đơn vị, so với 36,8 theo phương trình. 2. Nó cho $-100$ đơn vị.
:::

::: solution exr:f5-03-shrinking-steps
1. Một bước lấy đi phần $0.2 \times 5 = 1$, nên không còn gì. Hai bước cho $100 \times 0.5^2 = 25$, và năm bước cho $100 \times 0.8^5 = 32.8$. Nghiệm là $100\,e^{-1} = 36.8$. Một bước lấy tốc độ mất ở thời điểm đầu của nó cho cả bước, nên nó lấy đi quá nhiều.
2. Phần mất sẽ là $0.2 \times 10 = 2$, nên quy tắc lấy 200 ra khỏi 100. Phương trình không thể xuống dưới không, nhưng một quy tắc với bước dài thì có thể. Bước nên ngắn hơn nhiều so với $1/g$, ở đây là 5 giờ.
:::

::: answer exr:f5-03-two-people
1. 9,3 phần trăm và 25 phần trăm, khác nhau 2,7 lần. 2. Số lần ấy lớn dần theo thời gian và là 7,2 sau 24 giờ.
:::

::: solution exr:f5-03-two-people
1. Mười hai giờ là 3,43 lần thời gian bán huỷ của người thứ nhất và 2 lần của người thứ hai. Các phần còn lại là $2^{-3.43} = 0.093$ và $2^{-2} = 0.25$.
2. Thời gian bán huỷ đứng trong số mũ. Tỉ số của hai phần là $e^{(g_1 - g_2)\,t}$, và nó lớn lên chừng nào bạn còn đợi. Sau thời gian gấp đôi, nó là 2,7 nhân 2,7.
:::

::: answer exr:f5-03-outer-eggs
1. $g = 0.041$ mỗi phút, và độ lệch giảm một nửa sau 17 phút. 2. 0,035; 0,050; 0,045 và 0,035 mỗi phút. Chúng nhảy lên nhảy xuống.
:::

::: solution exr:f5-03-outer-eggs
1. Các độ lệch là 21,39; 16,30; 10,69; 7,76 và 5,55 độ. Vậy $g = \ln(21.39/5.55)/32.9 = 0.0410$ mỗi phút, và $0.693/0.0410 = 16.9$ phút.
2. Logarit của bốn tỉ số là 0,272; 0,422; 0,320 và 0,335, qua 7,8; 8,5; 7,1 và 9,5 phút. Các tốc độ đi lên rồi lại đi xuống, nên một con số $g$ với chút phân tán tả nhóm này đủ tốt.
:::

::: answer exr:f5-03-design-milk
Chỉ thay đổi sữa, và so phần độ lệch mất đi mỗi phút.
:::

::: solution exr:f5-03-design-milk
Một kế hoạch tốt: hai cái ly giống nhau, một ly có trà và sữa, ly kia có trà và một lượng nước bằng lượng sữa. Thể tích, nhiệt độ ban đầu và cái bàn đều như nhau. Đọc cứ hai phút một lần trong 40 phút và tìm $g$ từ độ dốc của logarit của độ lệch. Lặp lại năm lần và đổi chỗ hai ly. Bạn của bạn sai nếu trong phần lớn các lần, $g$ khi có sữa bằng hoặc lớn hơn $g$ khi không có sữa.
:::

::: answer exr:f5-03-judge-page
Cả hai câu đều sai. Sau 11,4 giờ vẫn còn một phần tư, và thời gian bán huỷ dài hơn trung bình không phải là dấu hiệu của bệnh.
:::

::: solution exr:f5-03-judge-page
11,4 giờ là hai lần thời gian bán huỷ, nên còn 25 phần trăm. Câu thứ hai biến một số trung bình thành một giới hạn. Trong một nhóm, nhiều người khoẻ mạnh nằm trên trung bình và nhiều người nằm dưới. Hút thuốc và thuốc tránh thai cũng làm thời gian ấy thay đổi.
:::

::: answer exr:f5-03-lake
1. $dx/dt = -g\,x$ với $g = 0.025$ mỗi ngày. 2. 28 ngày và 120 ngày. 3. Chẳng hạn, nước sâu không trộn lẫn.
:::

::: solution exr:f5-03-lake
1. Mỗi ngày, phần $50{,}000/2{,}000{,}000 = 0.025$ của nước chảy ra và đem theo cùng một phần của muối.
2. $0.693/0.025 = 27.7$ ngày. Từ $e^{-0.025\,t} = 0.05$ suy ra $t = \ln 20/0.025 = 120$ ngày.
3. Vào mùa hè, nước ấm thường nằm trên nước lạnh, và nước sông chảy qua ở phía trên.
:::

::: answer exr:f5-03-straight-fall
1. Lượng bằng nhau, 14 mỗi giờ. 2. 37 thay vì 24. 3. Gần cuối, enzyme không còn đầy chỗ nữa.
:::

::: solution exr:f5-03-straight-fall
1. Mỗi hiệu là 14, còn các thừa số giảm từ 0,83 xuống 0,63.
2. Thừa số của giờ đầu là $66/80 = 0.825$, và $80 \times 0.825^4 = 37$. Hai điểm không phân biệt được hai định luật.
3. Quy luật sẽ cho 10. Dưới khoảng 20 mg trong 100 mL, sự mất đi chuyển sang phần bằng nhau, nên còn lại nhiều hơn một chút.
:::

::: answer exr:f5-03-two-ways-out
1. $dc/dt = -(g_1 + g_2)\,c$. 2. 2 giờ, vì các tốc độ cộng lại với nhau còn các thời gian thì không.
:::

::: solution exr:f5-03-two-ways-out
1. Cộng hai dòng đi ra, $g_1 c$ và $g_2 c$.
2. Tổng các tốc độ là $\ln 2 \times (1/6 + 1/3) = \ln 2/2$, nên thời gian bán huỷ là 2 giờ. Nếu nó là trung bình, 4,5 giờ, thì thận khi không có gan lại loại chất ấy nhanh hơn khi có gan.
:::

::: hint exr:f5-03-mean-stay-proof
Trung bình là tổng của mỗi thời gian lưu nhân với phần của nó, $\int_0^\infty t\,g\,e^{-g t}\,dt$. Hãy lấy đạo hàm của $-(t + 1/g)\,e^{-g t}$.
:::

::: answer exr:f5-03-mean-stay-proof
Đạo hàm là $-e^{-g t} + (g t + 1)\,e^{-g t} = g\,t\,e^{-g t}$. Hàm này bằng 0 ở vô cực, vì hàm mũ giảm nhanh hơn $t$ tăng, và bằng $-1/g$ tại không. Tích phân là hiệu của hai giá trị, $1/g$.

Tại thời gian bán huỷ, một nửa đã ra đi. Một số trong nửa còn lại ở lại rất lâu. Chúng kéo trung bình lên và để nguyên điểm giữa.
:::

::: hint exr:f5-03-below-zero
Vế phải của phương trình có $x$ không? Nếu không, loại đường nào có độ dốc không đổi?
:::

::: answer exr:f5-03-below-zero
1. $dx/dt = k - m$, nên $x = x_0 + (k - m)\,t$, một đường thẳng.
2. Với $x_0 \ge 0$, con số không bao giờ xuống dưới không đúng khi $k \ge m$. Nếu $k < m$, nó chạm không tại thời điểm $x_0/(m - k)$ rồi xuống dưới.
3. Mệnh đề cần một khoản mất có dạng $g\,x$, khoản này biến mất khi không còn con nào. Một cách sửa: người trông ruộng bắt $m$ con mỗi giờ chừng nào còn cò, và khi ruộng trống thì nhiều nhất là bắt những con vừa bay tới.
:::

::: hint exr:f5-03-gut-then-blood
Dòng đi ra khỏi ruột chính là dòng đi vào máu. Với phần 3, lượng ấy lớn nhất khi tốc độ thay đổi của nó bằng không.
:::

::: answer exr:f5-03-gut-then-blood
1. Một mũi tên ghi $h a$ đi từ ruột vào máu, và một mũi tên ghi $g b$ đi ra khỏi máu. Vậy $da/dt = -h\,a$ và $db/dt = h\,a - g\,b$.
2. $a = a_0\,e^{-h t}$. Viết $f = a_0 h/(h - g)$. Khi đó $db/dt = f\left(h\,e^{-h t} - g\,e^{-g t}\right)$. Và $h a - g b = (a_0 h + g f)\,e^{-h t} - g f\,e^{-g t}$. Hai vế như nhau, vì $a_0 h + g f = f\,(h - g) + g f = f h$. Lúc đầu $b = 0$.
3. $h\,e^{-h t} = g\,e^{-g t}$ cho $t = \ln(h/g)/(h - g) = 1.5$ giờ. Khi ấy phần trong máu là $1.064 \times (0.836 - 0.050) = 0.84$.
4. Hàm chậm hơn, $e^{-g t}$, vì hàm kia đã tắt. Nếu ruột chậm hơn gan, độ dốc ở phần cuối sẽ kể về ruột.
:::
