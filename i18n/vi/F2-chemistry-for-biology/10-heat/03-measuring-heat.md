---
title: Đo nhiệt lượng
source: content/F2-chemistry-for-biology/10-heat/03-measuring-heat.md
source_hash: 95200bfc
translator: agent:f2-ch10
reviewed_by: ""
---

Lavoisier hứng nhiệt trong nước đá tan. Cách hiện đại thì nhẹ nhàng hơn và dễ hơn: để nhiệt làm ấm một khối lượng nước đã biết, và đo xem nước ấm lên bao nhiêu. Từ độ tăng nhiệt độ bạn có thể tính ra lượng nhiệt. Đây là phương pháp của cả chương, và nó có một cái tên.

::: definition def:f2-10-calorimetry (Phép đo nhiệt lượng) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**Phép đo nhiệt lượng** là việc đo một lượng nhiệt bằng sự thay đổi nhiệt độ mà nó gây ra. Dụng cụ là một nhiệt lượng kế: một bình chứa một khối lượng nước đã biết, được che chắn kĩ khỏi căn phòng, với một nhiệt kế và một cái que khuấy. Một phản ứng được chạy sao cho nhiệt của nó truyền vào nước, và lượng nhiệt được đọc ra từ mức nước ấm lên.
:::

Để biến một độ tăng nhiệt độ thành một lượng nhiệt, bạn cần một dữ kiện về nước: cần bao nhiêu năng lượng để làm ấm nó. Cần khoảng \qty{4.18}{J} để làm ấm một gam nước lên một kelvin [@flowers2019]. Con số này là nhiệt dung riêng của nước, viết là $c_p$, và của nước thì cao: nước thấm vào một lượng nhiệt lớn chỉ với một độ tăng nhiệt độ nhỏ. Đó là lí do biển chậm ấm lên, và là lí do máu của bạn có thể mang nhiệt đi khắp cơ thể. Lượng nhiệt làm ấm một khối lượng $m$ nước lên một độ biến thiên nhiệt độ $\Delta T$ là
$$ q = m\,c_p\,\Delta T. $$

Ở đây $q$ là nhiệt lượng, tính bằng jun. Phương trình này là trái tim của phép đo nhiệt lượng: đo khối lượng nước và độ tăng nhiệt độ của nó, và lượng nhiệt sẽ theo ra. @fig:f2-10-calorimeter cho thấy một nhiệt lượng kế đơn giản, không hơn một cái cốc, một cái nắp, một nhiệt kế và một que khuấy.

::: figure fig:f2-10-calorimeter {fig=f2-10-calorimeter width=0.8 alt="Một mặt cắt của một nhiệt lượng kế cốc cà phê đơn giản. Một cái cốc cách nhiệt chứa nước, vẽ thành một vùng tô bóng. Một cái nắp đậy lên trên. Một nhiệt kế thọc qua nắp vào nước, với vạch chia của nó được đánh dấu. Một que khuấy cũng thọc vào. Một nhãn chỉ vào nước và ghi khối lượng đã biết m. Một nhãn trên nhiệt kế ghi độ tăng nhiệt độ delta T. Dưới cốc là phương trình q bằng m nhân c chỉ số p nhân delta T."}
Một nhiệt lượng kế cốc cà phê. Cái cốc cách nhiệt chứa một khối lượng nước đã biết. Một nhiệt kế đọc nhiệt độ của nó và một que khuấy giữ cho độ ấm đều. Một phản ứng chạy trong nước truyền nhiệt của nó cho nước, và độ tăng nhiệt độ, đưa vào $q = m\,c_p\,\Delta T$, cho ra lượng nhiệt.
:::

Hãy làm một ví dụ, để thấy độ lớn của các con số.

::: example ex:f2-10-warm-water (Lượng nhiệt làm ấm một cốc nước)
Một phản ứng làm ấm \qty{200}{g} nước lên \qty{20}{K}, tức là lên 20 độ. Nhiệt dung riêng của nước là $c_p = \qty{4.18}{J/(g K)}$. Nước đã thu vào bao nhiêu nhiệt?

Đưa các con số vào phương trình.
$$ q = m\,c_p\,\Delta T = \qty{200}{g} \times \qty{4.18}{J/(g K)} \times \qty{20}{K} = \qty{1.67e4}{J}. $$
Vậy nước đã thu vào khoảng \qty{1.67e4}{J}, tức \qty{16.7}{kJ}. Nếu phản ứng đã trao lượng nhiệt này cho nước, thì nhiệt của phản ứng là $-\qty{16.7}{kJ}$: âm, vì hệ đã trao năng lượng ra, như @sec:heat-that-flows đã nêu.
:::

Một nhiệt lượng kế cốc cà phê đơn giản hoạt động tốt với một phản ứng chạy trong nước, chẳng hạn hoà tan một muối hay trộn hai dung dịch. Để đốt một nhiên liệu bạn cần một dụng cụ chắc chắn hơn, một nhiệt lượng kế bom: một buồng thép kín trong đó mẫu được đốt trong oxygen tinh khiết dưới áp suất, bao quanh bởi một lớp vỏ nước đã cân. Buồng kín và oxygen nén làm cho nó là một dụng cụ của phòng thí nghiệm, không phải của căn bếp, nên trong sách này nhiệt lượng kế bom ở lại trong các đoạn phim và dữ liệu. Với ở nhà, mục sau dùng một phiên bản mở an toàn để đốt một hạt lạc, với một ngọn lửa do người lớn trông.

::: check chk:f2-10-specific-heat
Cần khoảng \qty{4.18}{J} để làm ấm một gam nước lên một kelvin. Bao nhiêu nhiệt làm ấm \qty{500}{g} nước lên \qty{10}{K}? Dùng $q = m\,c_p\,\Delta T$.
:::

::: check chk:f2-10-why-water
Nước có nhiệt dung riêng cao. Hãy nói điều này nghĩa là gì, và cho một lí do nó quan trọng với cơ thể.
:::

::: check chk:f2-10-bomb
Vì sao người ta dùng một nhiệt lượng kế bom, chứ không phải một nhiệt lượng kế cốc cà phê, để đo năng lượng của một thức ăn đốt trong oxygen? Cho một lí do nó thuộc về phòng thí nghiệm, không phải căn bếp.
:::
