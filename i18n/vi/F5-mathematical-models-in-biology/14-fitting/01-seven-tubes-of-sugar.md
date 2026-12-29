---
title: Bảy ống nước đường
source: content/F5-mathematical-models-in-biology/14-fitting/01-seven-tubes-of-sugar.md
source_hash: "d2c34ed1"
translator: agent:f5-ch14
reviewed_by: ""
---

Hãy giơ ống loãng nhất trong bảy ống lên trước ánh đèn. Trong đó có \qty{5.2}{mmol/L} đường mía, chưa tới nửa thìa cà phê trong một lít. Enzyme trong ống cắt chậm, vì phần lớn thời gian nó phải đợi phân tử đường kế tiếp. Trong ống đặc nhất, với \qty{333}{mmol/L}, chỗ nào cũng có đường, và enzyme cắt nhanh hết mức có thể.

Nước đường làm quay mặt phẳng của ánh sáng phân cực, còn đường đã bị cắt thì làm nó quay theo chiều ngược lại. Vì thế Michaelis và Menten đọc tốc độ như một góc: bao nhiêu phần nghìn độ trong một phút, tức là miliđộ mỗi phút. Cả chương này dùng đơn vị đó. Tập M1 kể về chính thí nghiệm.

| Đường, mmol/L | 5,2 | 10,4 | 20,8 | 41,6 | 83,3 | 167 | 333 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tốc độ, miliđộ mỗi phút | 8,7 | 14,7 | 21,1 | 26,7 | 32,4 | 36,4 | 36,4 |

## Một quy luật có hai chỗ trống

Chương 6, Liên kết và enzyme, dựng quy luật này từ các bước làm việc của enzyme. Nói bằng lời: tốc độ bằng tốc độ cao nhất nhân với phần enzyme đang giữ một phân tử đường. Viết bằng chữ, với $v$ là tốc độ và $s$ là lượng đường,

$$ v = V_\mathrm{max}\,\frac{s}{K_\mathrm{M} + s}. $$ {#eq:f5-14-rate}

Đây là [[michaelis-menten-equation>|phương trình Michaelis-Menten]]. Hai [[model-parameter|tham số]] của nó là $V_\mathrm{max}$, tốc độ cao nhất, và $K_\mathrm{M}$, [[michaelis-constant>|hằng số Michaelis]]: lượng đường mà ở đó tốc độ bằng một nửa tốc độ cao nhất. Thử lại xem: khi $s = K_\mathrm{M}$ thì phân số bằng $1/2$.

Quy luật cố định *hình dạng*. Hai tham số nói đường cong lên cao tới đâu và vươn sang phải bao xa.

## Ba lần đoán

Bây giờ hãy đoán. Ba sinh viên nhìn vào bảng và chọn ba cặp số.

- Sinh viên A: "Đường cong lên tới 36, và nửa của 36 đạt được ở gần 10." Vậy $V_\mathrm{max} = 36$ và $K_\mathrm{M} = 10$.
- Sinh viên B: "Ở cuối nó vẫn còn lên một chút." Vậy 40 và 20.
- Sinh viên C: "Nó còn phải lên xa nữa." Vậy 45 và 30.

Đặt từng cặp vào @eq:f5-14-rate rồi tính tốc độ cho mỗi ống. Với sinh viên B và ống 20,8, mô hình cho $40 \times 20.8/40.8 = 20.4$. Ống ấy cho 21,1. *Phần dư* là tốc độ đo được trừ đi tốc độ của mô hình, ở đây là $21.1 - 20.4 = 0.7$. Làm như vậy cho mọi ống:

| Đường | Đo được | Phần dư của A (36; 10) | Phần dư của B (40; 20) | Phần dư của C (45; 30) |
| --- | --- | --- | --- | --- |
| 5,2 | 8,7 | −3,7 | 0,4 | 2,0 |
| 10,4 | 14,7 | −3,7 | 1,0 | 3,1 |
| 20,8 | 21,1 | −3,2 | 0,7 | 2,7 |
| 41,6 | 26,7 | −2,4 | −0,4 | 0,5 |
| 83,3 | 32,4 | 0,2 | 0,1 | −0,7 |
| 167 | 36,4 | 2,4 | 0,6 | −1,8 |
| 333 | 36,4 | 1,4 | −1,4 | −4,9 |
| **Tổng bình phương** | | **51** | **4,1** | **49** |

B trông có vẻ tốt nhất. Nhưng bạn muốn có một con số cho mỗi đường cong, để một người lạ, hay một cái máy, cũng đi tới cùng một phán quyết. Cộng các phần dư lại thì không được. Với C, tổng của chúng chỉ là 0,9, vì những phần dư lớn lên và xuống đã triệt tiêu nhau.

Vì vậy hãy bình phương từng phần dư trước, rồi mới cộng. Bình phương thì không bao giờ âm, và một phần dư bằng 4 bị phạt gấp mười sáu lần một phần dư bằng 1. Tập F4 làm đúng như thế cho đường thẳng, dưới tên gọi [[least-squares>|bình phương tối thiểu]]. Ta gọi tổng ấy là *độ lệch*, $M$:

<!-- bhb:allow U002 the gaps are written as words -->
$$ M = (\text{phần dư}_1)^2 + (\text{phần dư}_2)^2 + \dots + (\text{phần dư}_7)^2 . $$ {#eq:f5-14-misfit}

Độ lệch có đơn vị, đó là bình phương đơn vị của dữ liệu. Và nó chỉ bằng không khi đường cong đi qua đúng mọi điểm.

::: definition def:f5-14-model-fitting (Khớp mô hình) {lean="none: a name for a way of working with data, with no statement to prove"}
**Khớp mô hình** là việc tìm những tham số khiến một mô hình cho trước tới gần dữ liệu cho trước nhất. Mô hình nói những đường cong nào được phép. Một thước đo như độ lệch nói thế nào là "gần nhất".
:::

Vậy muốn khớp thì cần ba thứ: dữ liệu, một mô hình và một thước đo khoảng cách. Đổi một thứ thì các con số tốt nhất cũng đổi.

## Vòng lặp

Mọi phép khớp trong chương này, bằng tay hay bằng máy, đều là một vòng lặp (@fig:f5-14-fit-loop).

::: mechanism mech:f5-14-fit-loop (Vòng lặp của một phép khớp)
1. Đoán các tham số rồi vẽ đường cong.
2. Đo phần dư ở mỗi điểm.
3. Bình phương các phần dư rồi cộng lại: đó là độ lệch.
4. Đổi các tham số một chút. Nếu độ lệch giảm thì giữ thay đổi ấy, rồi quay lại bước 2. Dừng khi không thay đổi nhỏ nào còn giúp được nữa.

::: figure fig:f5-14-fit-loop {fig=f5-14-fit-loop width=1 alt="Bốn bản của một đồ thị với cùng bảy chấm. Ở bản đầu, một đường cong đứt nét chạy quá cao ở bên trái và quá thấp ở bên phải. Ở bản thứ hai, những thanh đứng nối từng chấm với đường cong. Ở bản thứ ba, các hình vuông dựng trên những thanh ấy. Ở bản thứ tư, một đường cong mới chạy qua các chấm, và các hình vuông nhỏ xíu."}
Bốn bước cho các ống của năm 1913, từ lần đoán của sinh viên A tới đường cong tốt nhất. Trục đường là trục logarit, để các ống loãng không chen chúc, và trục tốc độ bắt đầu từ 4. Dữ liệu từ [@michaelis1913].
:::
:::

Vòng lặp không bao giờ hỏi mô hình có đúng hay không. Nó tìm đường cong tốt nhất trong họ mà bạn cho phép. Nếu họ ấy sai, nó trả về thành viên ít tệ nhất, với cùng vẻ mặt bình thản.

::: check chk:f5-14-one-gap
Với ống \qty{41.6}{mmol/L}, hãy tính tốc độ theo sinh viên A và sinh viên C rồi kiểm tra hai phần dư trong bảng.
:::

::: check chk:f5-14-exact-curve
Một người bạn vẽ một đường cong đi qua đúng cả bảy điểm, với bảy tham số. Độ lệch của nó bằng không. Nó có khớp tốt hơn không? Bạn sẽ yêu cầu nó làm gì?
:::
