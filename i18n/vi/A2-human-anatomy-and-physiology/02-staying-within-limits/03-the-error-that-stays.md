---
title: Sai lệch ở lại
source: content/A2-human-anatomy-and-physiology/02-staying-within-limits/03-the-error-that-stays.md
source_hash: "3647fc3a"
translator: agent:a2-ch02
reviewed_by: ""
---

Hãy trở lại với Blagden và chiếc nhiệt kế dưới lưỡi. Căn phòng ở 92 °C. Số đọc là \qty{36.7}{°C}, cao hơn thường lệ hơn nửa độ một chút [@blagden1775]. Con số nhỏ này là đề tài của cả mục. Vì sao nó không bằng không?

## Vì sao không thể bằng không

Nhiệt từ căn phòng đi vào không ngừng. Muốn giữ lõi ổn định, việc làm mát phải lớn bằng tải ấy. Nhưng trong một vòng điều hoà ngược, việc làm mát do sai lệch gọi ra. Nếu sai lệch bằng không, không có gì gọi thêm việc làm mát, và lõi sẽ ấm lên. Vậy một tải kéo dài cần một đáp ứng kéo dài, và điều đó cần một sai lệch kéo dài.

Nó giống như tựa vào một cánh cửa có lò xo. Chừng nào bạn còn tựa, cửa còn hé một chút, và lò xo cứng hơn làm khe hở nhỏ hơn.

Bây giờ ta viết điều này ra. Ta cần bốn chữ cái.

- $x$ là khoảng cách từ điều kiện đến điểm đặt của nó.
- $L$ là *tải*: giá trị sẽ dời đi nhanh bao nhiêu nếu không có gì chống lại.
- $k$ là *phần rò*: phần trở về mà không cần điều khiển gì, tính cho mỗi đơn vị khoảng cách. Một cơ thể ấm hơn mất thêm một ít nhiệt vào không khí, như một cái bình vậy.
- $g$ là *đáp ứng* của vòng cho mỗi đơn vị khoảng cách.

::: model mod:a2-02-leaky-loop (Một vòng có phần rò và tải đều) {lean="none: the assumptions are about a living body; the mathematics is in the two propositions"}
*Giả định.* Tải $L$ không đổi. Phần rò và đáp ứng đều tỉ lệ với khoảng cách $x$, theo cả hai hướng. Đáp ứng không bị trễ và không có giới hạn trên.

*Phương trình.* Tốc độ thay đổi bằng tải trừ phần rò trừ đáp ứng:
$$ \frac{dx}{dt} = L - k\,x - g\,x = L - (k + g)\,x. $$ {#eq:a2-02-loop}

*Chỗ nó không đúng.* Một đáp ứng thật có giới hạn trên và có độ trễ, và nhiều đáp ứng chỉ bắt đầu khi vượt một ngưỡng. Mô hình đúng với khoảng cách nhỏ và thay đổi chậm.
:::

Trong Tập F5, Chương 3, một phương trình dạng này đếm những con chim đến và đi. Điểm mới là tổng $k + g$: phần rò và sự điều khiển kéo về cùng một phía.

::: proposition prop:a2-02-error-that-remains (Sai lệch còn lại)
Cho $L > 0$ và $k + g > 0$, và cho $x$ thay đổi như trong @eq:a2-02-loop. Khi đó có đúng một khoảng cách mà tại đó $x$ nằm yên:
$$ x^{*} = \frac{L}{k + g}. $$
Nó nhỏ đi khi $g$ lớn lên, và nó không bao giờ bằng không.
:::

::: proof
*Bước 1: nằm yên nghĩa là gì.* Giá trị nằm yên tại $x^{*}$ khi tốc độ thay đổi của nó ở đó bằng không: $L - (k + g)\,x^{*} = 0$.

*Bước 2: giải.* Cộng $(k + g)\,x^{*}$ vào hai vế: $(k + g)\,x^{*} = L$. Số $k + g$ lớn hơn không, nên ta được phép chia cho nó. Ta có $x^{*} = L/(k + g)$ và không có giá trị nào khác.

*Bước 3: đáp ứng lớn hơn.* Lấy hai đáp ứng $g_1 < g_2$, đều có $k + g_1 > 0$. Khi đó $0 < k + g_1 < k + g_2$. Trong hai phân số có cùng tử số dương, phân số nào có mẫu số lớn hơn thì nhỏ hơn. Vậy $L/(k + g_2) < L/(k + g_1)$.

*Bước 4: không bao giờ bằng không.* Một số dương chia cho một số dương là số dương. Vậy $x^{*} > 0$, dù $g$ lớn đến đâu.
:::

Chứng minh này nói về mô hình. Một cơ thể có giống mô hình hay không thì chỉ số đo mới nói được.

::: example ex:a2-02-how-strong (Cùng một tải với bốn đáp ứng)
*Bằng lời.* Chia tải cho tổng của phần rò và đáp ứng.

Chuyến đạp xe thong thả có tải $L = \qty{4}{K/h}$. Phần rò là $k = \qty{0.2}{1/h}$. Với đáp ứng $g = \qty{7.8}{1/h}$, khoảng cách khi đã yên là
$$ x^{*} = \frac{L}{k + g} = \qty{0.50}{K}. $$

Khi không có đáp ứng nào, chỉ còn phần rò, và $x^{*} = L/k = \qty{20}{K}$. Không cơ thể nào sống qua được điều đó.

*Điều cần thấy.* Đáp ứng 1,8 mỗi giờ cho 2,0 °C, và đáp ứng 15,8 cho 0,25 °C. Muốn khoảng cách còn một nửa, bạn phải nhân đôi $k + g$.
:::

@fig:a2-02-error-that-stays cho thấy đường đi tới các giá trị này, và toàn bộ đường cong của công thức.

::: figure fig:a2-02-error-that-stays {fig=a2-02-error-that-stays width=1 alt="Hai đồ thị. Trái: khoảng cách đến điểm đặt, tính bằng độ, theo số phút từ 0 đến 120. Tải bắt đầu ở 0. Ba đường cong đi lên rồi nằm ngang, ở 2,0 với đáp ứng yếu, ở 0,5 với đáp ứng vừa và ở 0,25 với đáp ứng mạnh. Không đường nào trở về vạch số không. Phải: khoảng cách khi đã yên theo độ mạnh của đáp ứng g từ 0 đến 20 mỗi giờ. Đường cong lúc đầu xuống dốc rồi thoải dần, và luôn ở trên số không."}
Một tải kéo dài, với ba độ mạnh của đáp ứng. Trái: đường cong nào cũng nằm ngang ở trên số không. Phải: khoảng cách khi đã yên theo công thức. Tải là 4 °C trong một giờ, và phần rò là 0,2 mỗi giờ. Đây là số tròn của mô hình.
:::

::: simulation sim:a2-02-setpoint (Cơ thể ở gần mức nghỉ đến đâu) {sim=setpoint}
Chương trình `setpoint` theo dõi nhiệt độ của một cơ thể tự đặt ra, lúc nghỉ ở 37 °C. Một tải đều đặn làm nó ấm lên 2 °C mỗi giờ. Cứ mỗi độ lệch khỏi mức nghỉ, sự rò nhiệt lấy lại 0,5 °C mỗi giờ, và đáp ứng của cơ thể lấy lại thêm 3,5 °C. Chương trình chờ đến khi nhiệt độ không đổi nữa, và ghi diễn biến vào `sims/A2/setpoint/out/`. Cơ thể đạt đến 37,5 °C, tức là còn lệch 0,5 °C. Khi không có đáp ứng, nó đạt đến 41 °C. Bây giờ hãy làm cho sự rò nhiệt và đáp ứng cộng lại mạnh gấp đôi, với đáp ứng bằng 7,5. Độ lệch còn lại giảm xuống 0,25 °C, và nó không bằng không. Khi tải dừng, nửa đường trở về mất 10,4 phút với đáp ứng mặc định và 83,2 phút khi không có đáp ứng. Đây là một mô hình để dạy học với các con số tự đặt ra. Nó không phải là dụng cụ y tế, và nó không đưa ra lời khuyên nào về sốt, nóng hay lạnh.

*Điều nó bỏ qua.* Đáp ứng đến ngay lập tức, còn cảm biến thật và đáp ứng thật thì cần thời gian. Một đáp ứng mạnh mà đến muộn có thể làm nhiệt độ dao động lên xuống. Ở đây đáp ứng không có giới hạn, còn cơ thể thật chỉ tiết được một lượng mồ hôi nhất định. Nhiệt độ lúc nghỉ không bao giờ dời đi, dù trong cơ thể thật nó thay đổi theo giờ trong ngày và khi sốt.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./A2/setpoint -load -2`. Bây giờ tải làm cơ thể lạnh đi, và nó dừng ở 36,5 °C. Sau đó hãy chạy với `-gain 7`, một đáp ứng mạnh gấp đôi. Trước khi xem kết quả, hãy nói độ lệch còn lại bằng một nửa của 0,5 °C, nhiều hơn một nửa hay ít hơn.
:::

## Vậy sao không có một đáp ứng khổng lồ?

Nếu $g$ lớn hơn làm sai lệch nhỏ hơn, vì sao một cơ thể không có một đáp ứng khổng lồ? Một lí do là độ trễ mà mô hình bỏ qua. Một đáp ứng mạnh với tin cũ sẽ đi quá đà. Khi đó giá trị nằm ở phía bên kia, và đáp ứng mạnh với *điều đó* lại cũng đến muộn. Giá trị dao động qua lại. Bạn biết chuyện này từ vòi tắm có ống dẫn dài. Tập F5, Chương 8, cho thấy khi nào một vòng như thế biến thành nhịp, và @exr:a2-02-too-strong cho bạn thấy điều đó bằng bút chì.

Lí do thứ hai là đáp ứng có giá của nó. Mồ hôi tốn nước và muối. Run tốn thức ăn.

## Kiểm tra mô hình trên mười bốn người đạp xe

Công thức nói một điều kiểm tra được. Mức tăng của lõi phải phụ thuộc vào tải nhiệt, và phải tăng tỉ lệ với nó. Có một ý kiến đối lập: lõi ấm lên theo *mức gắng sức*, nghĩa là theo phần bạn dùng trong khả năng cao nhất của chính mình. Muốn phân biệt hai ý này, ta cần những người khác nhau về độ dẻo dai.

::: evidence ev:a2-02-heat-not-effort (Mức gắng sức hay nhiệt quyết định mức tăng?)
*Câu hỏi.* Hai người cùng khối lượng đạp xe cạnh nhau, một người có tập luyện và một người không. Lõi ấm lên theo nhiệt mà cơ thể sinh ra, hay theo phần đã dùng trong mức cao nhất của mỗi người?

*Phương pháp.* Ollie Jay và cộng sự chọn 14 người đàn ông có khối lượng khoảng \qty{78}{kg}. Bảy người có mức hấp thu oxygen tối đa cao và bảy người có mức thấp. Tất cả đạp xe 60 phút trong không khí ở \qty{24.8}{°C}. Một lần họ sinh ra cùng lượng nhiệt, và một lần họ gắng sức ở 60 phần trăm mức cao nhất của mình [@jay2011].

*Đối chứng.* Khối lượng được chọn cho bằng nhau, vì cơ thể lớn hơn ấm lên ít hơn với cùng lượng nhiệt. Mỗi người đều đạp cả hai lần.

*Kết quả.* Với cùng lượng nhiệt, 542 W và 535 W, lõi tăng \qty{0.87}{°C} ở cả hai nhóm. Với cùng mức gắng sức, nhóm dẻo dai sinh ra 834 W và tăng \qty{1.43}{°C}. Nhóm kém dẻo dai hơn sinh ra 600 W và tăng \qty{0.89}{°C}.

*Loại trừ.* Nếu mức gắng sức quyết định mức tăng thì lần đạp thứ hai phải cho mức tăng bằng nhau. Nếu chính độ dẻo dai quyết định thì lần thứ nhất phải cho mức tăng khác nhau. Cả hai điều đều không xảy ra.

*Còn bỏ ngỏ.* Đây là những người đàn ông trong một khí hậu ôn hoà, và trong một giờ. Trong không khí nóng ẩm, mồ hôi hết tác dụng từ sớm hơn nhiều, và khi đó không có giá trị ổn định nào.
:::

@fig:a2-02-heat-and-rise đặt cả hai lần đạp lên một đồ thị.

::: figure fig:a2-02-heat-and-rise {fig=a2-02-heat-and-rise width=0.8 alt="Đồ thị mức tăng nhiệt độ lõi, tính bằng độ, theo nhiệt sinh ra, tính bằng oát. Bốn điểm có vạch đứng: hai điểm sát nhau gần 540 oát và 0,87 độ, một điểm ở 600 oát và 0,89, một điểm ở 834 oát và 1,43. Một đường thẳng bắt đầu từ mức tăng bằng không ở 80 oát và đi qua gần cả bốn điểm. Dấu đặc là những người đàn ông dẻo dai, dấu rỗng là những người kém dẻo dai hơn."}
Mức tăng của lõi sau 60 phút đạp xe. Mỗi dấu là trung bình của bảy người, và mỗi vạch là một độ lệch chuẩn. Đường thẳng là mô hình. Con số tự do duy nhất của nó được định theo hai dấu bên trái và không thay đổi cho các dấu còn lại.
:::

::: example ex:a2-02-fit-and-test (Định con số một lần, rồi kiểm tra nó)
*Định con số.* Khối lượng trung bình là \qty{78}{kg}, nên 1 °C cần $78 \times 3.0 = 234$ kJ. Một người đàn ông khi nghỉ sinh ra khoảng 80 W, và vòng của anh cân bằng với mức đó. Vậy tải của lần đạp thứ nhất là $542 - 80 = 462$ W. Trong một giờ đó là 1 663 kJ, đủ để tăng $1663/234 = 7.1$ °C. Mức tăng đo được là 0,87 °C. Vậy $k + g$ vào khoảng $7.1/0.87 = 8.2$ mỗi giờ. Ta lấy 8.

*Kiểm tra.* Nhóm dẻo dai ở 834 W có tải $834 - 80 = 754$ W, tức là 11,6 °C trong một giờ. Công thức cho $11.6/8 = 1.45$ °C. Đo được: 1,43. Nhóm kia ở 600 W có tải 520 W, tức là 8,0 °C trong một giờ. Công thức cho $8.0/8 = 1.0$ °C. Đo được: 0,89, với độ lệch chuẩn 0,19.

*Điều đó có nghĩa gì.* Một con số, định theo một lần đạp, đến gần kết quả của hai lần khác. Nó không cho thấy rằng cơ thể không có ngưỡng và không có độ trễ.
:::

Điều này trả lời tiên đoán thứ nhất của bạn. Lõi của người đạp xe dừng ở mức cao hơn một chút và ở lại đó, chừng nào mồ hôi còn bay hơi được.

::: check chk:a2-02-double-load
Tải tăng gấp đôi, còn phần rò và đáp ứng giữ nguyên. Khoảng cách khi đã yên thay đổi ra sao?
:::

::: check chk:a2-02-half-answer
Một vòng có $k = 1$ và $g = 9$ mỗi giờ mất một nửa đáp ứng, nên $g$ giảm còn 4,5. Tải là \qty{2}{°C} trong một giờ. Hãy tính khoảng cách khi đã yên, trước và sau. Nó tăng theo hệ số nào, và vì sao hệ số ấy không phải là 2?
:::

Chuyến đạp xe kết thúc, và tải không còn. Cơ thể cần bao lâu để trở về?
