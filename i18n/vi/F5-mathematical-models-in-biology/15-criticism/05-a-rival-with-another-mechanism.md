---
title: Đối thủ có cơ chế khác
source: content/F5-mathematical-models-in-biology/15-criticism/05-a-rival-with-another-mechanism.md
source_hash: "c04fd2c7"
translator: agent:f5-ch15
reviewed_by: ""
---

Hãy nhìn mười nhóm thêm một lần, và lần này làm phép trừ. Mỗi nhóm đã dài thêm bao nhiêu từ lúc sinh đến lúc phân chia?

| Nhóm | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mới sinh (µm) | 1,68 | 1,82 | 1,89 | 1,96 | 2,02 | 2,08 | 2,15 | 2,23 | 2,36 | 2,92 |
| Phân chia (µm) | 4,23 | 4,29 | 4,36 | 4,41 | 4,44 | 4,49 | 4,59 | 4,61 | 4,78 | 5,28 |
| Dài thêm (µm) | 2,55 | 2,47 | 2,47 | 2,45 | 2,42 | 2,41 | 2,44 | 2,38 | 2,42 | 2,36 |

Từ nhóm đầu đến nhóm cuối, chiều dài lúc mới sinh tăng 74 phần trăm. Đoạn dài thêm chỉ giảm 7 phần trăm. Tế bào dài thêm gần như cùng một đoạn, dù sinh ra ngắn hay dài.

::: model mod:f5-15-adder (Quy tắc cộng thêm) {lean="none: a set of assumptions about cells, with no statement to prove"}
*Giả định.* Mỗi tế bào dài thêm cùng một đoạn $\Delta$ từ lúc sinh đến lúc phân chia, dù lúc mới sinh nó dài bao nhiêu. Tế bào con được theo dõi nhận phần $f$ của chiều dài. Những gì khác nhau giữa các tế bào là do ngẫu nhiên.

*Quy tắc.*
$$ L_d = L_b + \Delta. $$ {#eq:f5-15-adder}

*Nó hỏng ở đâu.* Nó không nói làm sao tế bào biết được mình đã dài thêm bao nhiêu.
:::

Trong tiếng Anh quy tắc này có tên là *adder*.

## Một cơ chế không cần trí nhớ

Làm sao tế bào biết lúc mới sinh nó dài bao nhiêu? Nó không cần biết. Hãy để tế bào làm ra một loại protein, với lượng làm ra đi cùng nhịp với đoạn dài thêm. Protein ấy tụ lại ở giữa tế bào. Khi kho ở đó đủ lớn, tế bào phân chia và kho bị dùng hết. Tế bào sau bắt đầu với một cái kho rỗng. Khi đó đoạn dài thêm là đoạn làm đầy kho, và đoạn ấy như nhau ở tế bào ngắn và tế bào dài.

Đây là sự khác nhau về cơ chế chứ không phải về dạng của một đường cong. Tế bào thứ nhất có đồng hồ, tế bào thứ hai có thước, còn tế bào thứ ba có một cái kho bị vét rỗng ở mỗi lần phân chia. Những quy tắc loại này thuộc về [[cell-size-control>|sự kiểm soát kích thước tế bào]], và Tập C5 nói thêm về chúng.

Một đối thủ có giá trị nhất khi nó cũng rẻ như mô hình mà nó tấn công. Quy tắc cộng thêm có một tham số, giống như quy tắc đồng hồ và quy tắc thước đo. Giá trị $\Delta$ tốt nhất là hiệu của hai số trung bình, $4.548 - 2.111 = 2.437$ µm. Vậy nó cho cùng những số trung bình ấy, và ở đó nó không thể trượt. Giờ đến những phép thử mà nó có thể trượt.

**Phần dư.** Với mười nhóm, chúng đi từ $+0.12$ đến $-0.08$ µm. Đó là một phần tám khoảng của quy tắc đồng hồ. Mức sai điển hình là 0,63 µm. Một đường thẳng tự do, có thêm một tham số, cũng không làm tốt hơn: vẫn là 0,63.

**Một phần trăm.** Quy tắc cộng thêm có giữ được chiều dài đứng yên không? Phần suy ra tiếp theo trả lời câu này.

::: derivation der:f5-15-steady-length (Vì sao quy tắc cộng thêm giữ được chiều dài) {lean="none: two lines of algebra that the text does in full"}
Một tế bào dài $L_b$ lúc mới sinh sẽ phân chia ở chiều dài $L_b + \Delta$. Tế bào sau nhận phần $f$:
$$ L_b(n+1) = f\,\bigl(L_b(n) + \Delta\bigr). $$
Ở đây $n$ đếm các thế hệ. Tại điểm bất động $L^*$, chiều dài trở lại đúng như cũ:
$$ L^* = f L^* + f \Delta, \qquad (1 - f) L^* = f \Delta, \qquad L^* = \frac{f \Delta}{1 - f}. $$
Lấy quy tắc trừ đi dòng của điểm bất động, $L^* = f(L^* + \Delta)$:
$$ L_b(n+1) - L^* = f\,\bigl(L_b(n) - L^*\bigr). $$
Nói bằng lời: mỗi lần phân chia nhân khoảng lệch so với chiều dài bình thường với $f$. Phần $f$ nằm giữa 0 và 1, nên khoảng lệch co lại ở mỗi thế hệ, từ bất kì điểm xuất phát nào.
:::

::: example ex:f5-15-steady-length (Chiều dài khi đứng yên, và một phần trăm)
Với $f = 0.464$ và $\Delta = 2.437\ \text{µm}$, chiều dài lúc mới sinh lắng xuống ở
$$ \frac{0.464 \times 2.437\ \text{µm}}{1 - 0.464} = 2.11\ \text{µm}. $$
Tăng $\Delta$ thêm một phần trăm thì chiều dài tăng một phần trăm. Tăng $f$ thêm một phần trăm, thành $0.4686$, thì
$$ \frac{0.4686 \times 2.437\ \text{µm}}{1 - 0.4686} = 2.149\ \text{µm}, $$
tức là tăng 1,9 phần trăm. Để kiểm tra bằng những con số dễ, hãy lấy $f = 1/2$. Khi đó $L^* = \Delta$: tế bào sinh ra với đúng chiều dài mà nó sẽ thêm vào.
:::

Vậy cái kho làm được hai việc cùng lúc. Nó cho phần dư nằm ngang, và nó đưa dòng tế bào trở lại sau một tai nạn. Theo lời của Chương 2, Những bước rời rạc, độ dốc của quy tắc tại [[fixed-point|điểm bất động]] là $f$, khoảng một nửa. Quy tắc đồng hồ có độ dốc 1 ở đó và không đẩy gì trở lại. Quy tắc thước đo có độ dốc 0 và trở lại ngay lập tức.

## Dự báo cho những tế bào khởi đầu lệch

Ba độ dốc, vậy là ba dự báo. Chưa ai dùng chúng trong một phép khớp nào. Hãy tìm mọi tế bào ở 37 °C sinh ra dài hơn 1,3 lần số trung bình và còn theo dõi được thêm năm thế hệ. Có 472 tế bào như thế. Trung bình chúng dài 3,33 µm lúc mới sinh.

| Thế hệ | Đồng hồ (µm) | Thước đo (µm) | Cộng thêm (µm) | Đo được (µm) |
| --- | --- | --- | --- | --- |
| 0 | 3,33 | 3,33 | 3,33 | 3,33 |
| 1 | 3,33 | 2,11 | 2,68 | 2,73 |
| 2 | 3,33 | 2,11 | 2,37 | 2,40 |
| 3 | 3,33 | 2,11 | 2,23 | 2,24 |
| 4 | 3,33 | 2,11 | 2,17 | 2,19 |

Với quy tắc cộng thêm, hãy cộng 2,437 rồi nhân với 0,464, hết dòng này đến dòng khác: $0.464 \times (3.33 + 2.437) = 2.68$. Các tế bào đo được trở về chậm hơn một chút, nhưng đi sát con đường này. Những tế bào sinh ra ngắn cũng trở về theo cách ấy, từ phía dưới (@fig:f5-15-way-back).

::: figure fig:f5-15-way-back {fig=f5-15-way-back width=1 alt="Khung a: phần dư của quy tắc cộng thêm theo chiều dài lúc mới sinh: mười chấm lớn nằm sát đường số không trong một đám chấm nhỏ. Khung b: chiều dài lúc mới sinh theo thế hệ từ 0 đến 5. Các chấm của tế bào dài đi xuống từ 3,3 đến 2,2 và các chấm của tế bào ngắn leo từ 1,7 lên 2,1 micrômét. Đường liền của quy tắc cộng thêm đi theo chúng, đường gạch của quy tắc đồng hồ nằm ngang, đường chấm của quy tắc thước đo nhảy ngay về 2,1."}
Quy tắc cộng thêm ở 37 °C. (a) Phần dư của nó, vẽ như trong @fig:f5-15-timer-and-sizer. (b) Đường trở về của những tế bào sinh ra quá dài (472) và quá ngắn (1 258). Chấm là trung bình của các tế bào đo được, đường là ba quy tắc, không khớp lại gì cả. Dữ liệu từ [@tanouchi2017].
:::

Các nhóm khác đã tìm thấy cùng quy tắc ấy trong tế bào của họ. Năm 2014 Manuel Campos và cộng sự báo cáo nó ở *E. coli* và ở một loại vi khuẩn thứ hai [@campos2014]. Ít lâu sau Sattar Taheri-Araghi và cộng sự cũng vậy, và các tên gọi *timer*, *sizer* và *adder* có trong bài báo của họ [@taheriaraghi2015]. Ý tưởng thì cũ hơn. Năm 1997 W. J. Voorn và L. J. H. Koppes cân nhắc nhiều quy tắc và giữ lại quy tắc thêm một kích thước cố định, vì đó là quy tắc mà họ không bác bỏ được [@voorn1997].

## Giờ hãy phê phán kẻ thắng

Đừng dừng lại ở mô hình mà bạn thích. Ở 37 °C, phần dư của quy tắc cộng thêm vẫn hơi nghiêng: tế bào dài thêm ít hơn 7 phần trăm. Độ dốc ở đó là 0,93 hoặc nhỏ hơn, và ở 25 °C là 1,09, trong khi quy tắc cộng thêm cần 1. Mức sai điển hình 0,63 µm bằng một phần tư của $\Delta$, nên với một tế bào riêng lẻ thì đây là một dự báo kém. Quy tắc cộng thêm là một quy tắc tốt cho trung bình của nhiều tế bào, với một sai lệch nhỏ của riêng nó mà ai đó phải giải thích.

::: pitfall pit:f5-15-wrong-axis (Xếp theo kết quả)
Hãy xếp cũng những tế bào ấy theo chiều dài lúc *phân chia* rồi nhìn lại đoạn dài thêm. Bây giờ nó leo từ 1,91 µm ở nhóm đầu lên 3,47 ở nhóm cuối, và quy tắc cộng thêm có vẻ bị bác bỏ. Nhưng một tế bào ngẫu nhiên dài thêm nhiều thì sẽ dài lúc phân chia, và vì thế rơi vào nhóm cuối. Xếp theo kết quả tạo ra một cái dốc từ ngẫu nhiên. Hãy xếp theo thứ đã định trước khi ngẫu nhiên chen vào, ở đây là chiều dài lúc mới sinh. Kar và cộng sự cho thấy những đồ thị như thế đã làm người ta hiểu sai về sự lớn lên của tế bào ra sao [@kar2021].
:::

::: lab lab:f5-15-three-rules (Ba quy tắc ở một nhiệt độ khác) {kind=data data=dividing-rods minutes=40}
*Câu hỏi.* Ba quy tắc đã được xét xử ở 37 °C. Quy tắc nào đứng vững ở 25 °C?

*Dự đoán của bạn.* Hãy viết ngay bây giờ phần dư của mỗi quy tắc sẽ thay đổi ra sao từ nhóm đầu đến nhóm cuối.

*Việc cần làm.* Bạn cần giấy và một máy tính bỏ túi. Bảng này có 4 485 tế bào ở 25 °C chia thành mười nhóm, lấy từ tệp `ten-groups.csv` của bộ dữ liệu.

| Nhóm | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mới sinh (µm) | 1,46 | 1,61 | 1,70 | 1,78 | 1,87 | 1,97 | 2,09 | 2,27 | 2,58 | 3,40 |
| Phân chia (µm) | 3,82 | 4,01 | 4,17 | 4,10 | 4,25 | 4,42 | 4,54 | 4,75 | 5,04 | 5,95 |

1. Tính trung bình của mỗi hàng. Tìm $c$, $S$ và $\Delta$ từ hai số trung bình.
2. Tính phần dư của mười nhóm cho mỗi quy tắc.
3. Vẽ ba đồ thị phần dư trên cùng một thang, từ $-1.5$ đến $+1.5$ µm.
4. Nói bạn bác bỏ quy tắc nào và vì sao. Rồi nhìn đồ thị của kẻ thắng trên một thang lớn gấp mười lần.

*Điều gì có thể sai.* Trung bình của mười nhóm che mất độ phân tán của từng tế bào. Các nhóm được cắt theo chiều dài lúc mới sinh, và sai số của chiều dài ấy đẩy tế bào vào nhầm nhóm. Các sợi dài vẫn còn trong bảng, phần lớn ở nhóm 10.

*Tiếp theo.* Khuynh hướng nghiêng của kẻ thắng ở 25 °C ngược dấu với ở 37 °C. Hãy nghĩ ra một nguyên nhân trong tế bào và một nguyên nhân trong phép đo, rồi nói điều gì sẽ phân biệt được chúng.
:::

::: check chk:f5-15-way-back-of-short
Những tế bào sinh ra ngắn hơn 0,85 lần số trung bình có chiều dài trung bình 1,70 µm lúc mới sinh. Quy tắc cộng thêm nói trước điều gì cho con của chúng và cho con của những con ấy? Các trung bình đo được là 1,96 và 2,03 µm.
:::

::: check chk:f5-15-is-it-a-rival
Có người đưa ra một đối thủ của quy tắc cộng thêm: "$L_d$ là một parabol theo $L_b$ với ba con số tự do." Nó sai ít hơn một chút trên các tế bào đã thấy. Vì sao đây là một đối thủ yếu?
:::
