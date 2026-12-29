---
title: Đếm điện tích
source: content/M1-proteins-and-enzymes/02-twenty-side-chains/05-counting-the-charge.md
source_hash: "abaa0326"
translator: agent:m1-ch02
reviewed_by: ""
---

Hãy lấy bốn hạt và làm một peptide nhỏ trên giấy: alanine, aspartate, histidine, lysine. Viết bằng mã một chữ, nó là ADHK. Một nhúm bột khô của nó không có pH. Ngay khi bạn hoà tan nó, nước quyết định nó mang điện tích gì. Bạn có thể tìm điện tích ấy bằng cách đếm trên đầu ngón tay, rồi sau đó bằng một công thức.

## Năm nhóm, bốn loại nước

Những nhóm nào của ADHK có thể trao đổi proton? Có đầu amino trên alanine, các mạch bên của aspartate, histidine và lysine, và đầu carboxyl trên lysine. Như vậy có ba nhóm base và hai nhóm acid.

::: definition def:m1-02-net-charge (Điện tích tổng) {lean="none: a sum of signed charges, used here as a term of chemistry"}
**Điện tích tổng** của một phân tử là số điện tích dương trừ đi số điện tích âm của nó. Với nhiều bản trong một dung dịch, nó là một giá trị trung bình, nên không nhất thiết là số nguyên.
:::

Bây giờ hãy đặt peptide vào bốn loại nước, như trong @fig:m1-02-peptide-strip. Hãy nhớ quy tắc: một nhóm có pKa cao hơn pH thì giữ proton. Một nhóm có pKa thấp hơn pH thì đã mất proton.

::: mechanism mech:m1-02-charge-falls (Điện tích tổng của một peptide giảm thế nào khi pH tăng)
1. Ở pH 2 nước đầy proton, và nhóm nào cũng giữ một proton. Ba nhóm base mang điện dương. Hai nhóm acid trung hoà. Điện tích tổng là $+3$.
2. Ở pH 5, pH đã vượt qua 3,7. Mạch bên của aspartate và đầu carboxyl đã mất proton và mang điện âm. Ba nhóm base vẫn mang điện dương. Điện tích tổng là $+1$.
3. Ở pH 9,2, pH đã vượt qua cả 6,5 và 8,0. Histidine và đầu amino đã mất proton và trung hoà. Lysine vẫn mang điện dương. Cùng với hai điện tích âm, điện tích tổng là $-1$.
4. Ở pH 12, pH đã vượt qua cả 10,4. Lysine trung hoà. Còn lại hai điện tích âm, và điện tích tổng là $-2$.

::: figure fig:m1-02-peptide-strip {fig=m1-02-peptide-strip width=1 alt="Bốn phần, mỗi phần có cùng một chuỗi bốn hạt A, D, H và K từ trái sang phải, với một đầu amino và một đầu carboxyl. Phần a, pH 2: dấu cộng ở đầu amino, trên H và trên K, không có dấu trừ, tổng cộng 3. Phần b, pH 5: dấu cộng ở đầu amino, trên H và K, dấu trừ trên D và ở đầu carboxyl, tổng cộng 1. Phần c, pH 9,2: một dấu cộng trên K, dấu trừ trên D và ở đầu carboxyl, tổng trừ 1. Phần d, pH 12: dấu trừ trên D và ở đầu carboxyl, tổng trừ 2."}
Peptide ADHK trong bốn loại nước. Mỗi phần cho thấy trạng thái thường gặp nhất. Vòng tròn trống đánh dấu một nhóm có thể mang điện tích nhưng trung hoà ở pH này. Peptide là một ví dụ, và hình không theo tỉ lệ.
:::
:::

Hãy để ý chiều thay đổi. Ở mỗi bước có một proton rời đi, và mỗi proton mang theo một điện tích dương. Khi pH tăng, điện tích tổng chỉ có thể giảm. Đảo ngược lại, bạn có câu trả lời cho tiên đoán thứ nhất: khi bạn thêm acid, điện tích tổng tăng. Ở pH 2 nhóm âm đã trở nên trung hoà, còn các nhóm dương vẫn ở đó.

## Số nguyên trước, tổng chính xác sau

Đếm bằng số nguyên thì nhanh và đủ tốt chừng nào pH cách mỗi pKa ít nhất một đơn vị. Gần một pKa, nhóm ấy nửa ở bên này, nửa ở bên kia. Khi đó bạn cộng các phần.

Nói bằng lời: mỗi nhóm base góp $+1$ nhân với phần còn giữ proton. Mỗi nhóm acid góp $-1$ nhân với phần đã mất proton. Hãy cộng tất cả lại.

$$ q = \sum_\mathrm{base} \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} - \sum_\mathrm{acid} \frac{1}{1 + 10^{\mathrm{p}K_\mathrm{a} - \mathrm{pH}}} $$

Ở đây $q$ là điện tích tổng, đếm theo đơn vị điện tích của một proton.

::: example ex:m1-02-adhk-at-blood-ph (Điện tích của ADHK ở pH 7,4)
| Nhóm | pKa | Phần mang điện ở pH 7,4 | Điện tích |
| --- | --- | --- | --- |
| đầu amino | 8,0 | 0,80 | $+0.80$ |
| histidine | 6,5 | 0,11 | $+0.11$ |
| lysine | 10,4 | 1,00 | $+1.00$ |
| aspartate | 3,7 | 1,00 | $-1.00$ |
| đầu carboxyl | 3,7 | 1,00 | $-1.00$ |

Tổng là
$$ 0.80 + 0.11 + 1.00 - 1.00 - 1.00 = -0.09. $$
Trong máu, peptide này gần như không có điện tích tổng. Quy tắc số nguyên sẽ nói: đầu amino $+1$, lysine $+1$, histidine 0, aspartate và đầu carboxyl mỗi nhóm $-1$, vậy là 0. Hai kết quả gần nhau. Ở pH 6,5, giữa bậc của histidine, tổng chính xác là $+0.47$, và không số nguyên nào đúng.
:::

Điện tích của một proton không thể chẻ nhỏ, nên $-0.09$ là trung bình của nhiều bản. Tại một thời điểm, phần lớn các peptide có điện tích 0, một số có $-1$ và một số có $+1$.

## Một protein thật: lysozyme của trứng

Hãy quay lại @fig:m1-02-lysozyme-chain và đếm các dấu. Lysozyme có 6 lysine, 11 arginine và 1 histidine, và có 7 aspartate cùng 2 glutamate. Ba tyrosine của nó trung hoà cho đến pH 9. Tám cysteine của nó bị buộc thành từng cặp và không còn proton để mất. Hãy cộng thêm hai đầu.

::: example ex:m1-02-lysozyme-charge (Điện tích tổng của lysozyme ở pH 7)
Hãy dùng số nguyên. Ở pH 7, các lysine, các arginine và đầu amino mang điện dương, còn histidine phần lớn trung hoà:
$$ 6 + 11 + 1 = 18. $$
Các aspartate, các glutamate và đầu carboxyl mang điện âm:
$$ 7 + 2 + 1 = 10. $$
Điện tích tổng là
$$ 18 - 10 = 8. $$
Công thức dùng các phần cho $+8.2$ với bộ pKa của chương này.
:::

Vậy trong lòng trắng trứng, một phân tử lysozyme đi lại với tám điện tích dương dôi ra. Điều này có ích cho gà con, vì vách của vi khuẩn mang điện âm, và hai bên hút nhau.

Hãy trung thực về con số ấy. Công thức giả định rằng mỗi nhóm có pKa của một peptide ngắn và không cảm thấy các nhóm khác. Trong một protein đã gấp, cả hai giả định đều sai ở chi tiết. Với điện tích tổng, các sai lệch thường bù nhau, vì có giá trị dịch lên và có giá trị dịch xuống. Với một nhóm riêng lẻ thì không. Một điện tích tổng tính ra được dùng tốt để lập kế hoạch và không thay cho phép đo.

::: pitfall
Các nhóm amino và carboxyl ở bên trong chuỗi không được tính, vì chúng là những phần của liên kết peptide. Một chuỗi 129 gốc có một đầu amino và một đầu carboxyl, không phải 129 mỗi loại.
:::

::: check chk:m1-02-which-groups
Những nhóm nào của peptide Gly-Lys-Asp-Glu-Gly có thể trao đổi proton? Điện tích tổng ở pH 7 tính bằng số nguyên là bao nhiêu?
:::
