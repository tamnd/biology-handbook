---
title: Đếm các phân tử
source: content/C1-cell-biology/04-what-fills-a-cell/04-counting-the-molecules.md
source_hash: 54288f01
translator: agent:vi-2026-12
reviewed_by: ""
---

Các phần khối lượng thì có ích, nhưng chúng che mất điều làm cho một tế bào thành một đám đông: số phân tử khổng lồ. Một tế bào thì nhỏ, nên bạn có thể nghĩ các số đếm cũng nhỏ. Không phải vậy. Để thấy vì sao, chúng ta biến một nồng độ thành một số đếm. Công cụ là một phép tính ngắn, và nó dùng được cho mọi phân tử trong tế bào.

::: derivation der:count-from-conc (Từ một nồng độ đến một số đếm)
Một nồng độ $c$ là lượng chất trên mỗi thể tích, tính bằng mol trên lít. Để được số phân tử trong một tế bào, nhân nồng độ với thể tích $V$ của tế bào và với số phân tử trong một mol, tức hằng số Avogadro $N_A = \qty{6.0e23}{1/mol}$:
$$ N = c \, V \, N_A. $$
Nếu thay vào đó bạn biết khối lượng $m$ của một loại phân tử nào đó trong tế bào và khối lượng $M$ của một mol loại ấy, thì số đếm là
$$ N = \frac{m}{M} \, N_A. $$
Cả hai là cùng một ý: tìm xem có bao nhiêu mol, rồi nhân với số có trong một mol.
:::

Chúng ta dùng một tế bào mẫu gọn: một que *E. coli* với thể tích khoảng \qty{1}{\micro m^3}, tức \qty{1e-15}{L}, và khối lượng ướt khoảng \qty{1}{pg}. Đây là những con số trung bình tốt cho một tế bào đang lớn [@milo2015]. Hãy nhớ rằng các số đếm là gần đúng, chính xác đến khoảng một thừa số hai, bởi vì thể tích, phần nước và các nồng độ đều thay đổi theo tế bào.

::: estimate est:water-count (Bao nhiêu phân tử nước?)
Tế bào là \qty{1}{pg} và 70 phần trăm nước, nên khối lượng nước khoảng \qty{0.7}{pg} $= \qty{0.7e-12}{g}$. Một mol nước là \qty{18}{g}. Vậy
$$ N = \frac{\qty{0.7e-12}{g}}{\qty{18}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{2e10}{}. $$
Khoảng hai mươi nghìn triệu phân tử nước trong một vi khuẩn. Điều này trả lời câu hỏi dự đoán thứ nhất: con số lớn là đúng.
:::

::: estimate est:ion-count (Bao nhiêu ion potassium?)
Potassium bên trong khoảng \qty{0.2}{mol/L} (@ev:cell-ions). Trong một tế bào \qty{1e-15}{L},
$$ N = \qty{0.2}{mol/L} \times \qty{1e-15}{L} \times \qty{6.0e23}{1/mol} \approx \qty{1e8}{}. $$
Khoảng một trăm triệu ion potassium. Glutamate, ion âm chính, cho ra vài chục triệu theo cùng cách.
:::

::: estimate est:protein-count (Bao nhiêu phân tử protein?)
Khối lượng khô khoảng \qty{0.3}{pg}, và protein là 55 phần trăm của nó, nên khối lượng protein khoảng \qty{0.17}{pg} $= \qty{1.7e-13}{g}$. Một protein vi khuẩn điển hình có khối lượng khoảng \qty{30000}{g/mol}. Vậy
$$ N = \frac{\qty{1.7e-13}{g}}{\qty{30000}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{3e6}{}. $$
Vài triệu phân tử protein, thuộc vài nghìn loại khác nhau. Một phép đếm trực tiếp trong từng tế bào cho 2 đến 4 triệu, và con số đó khớp [@milo2013].
:::

Cùng phép tính ấy, chạy trên mỗi phần của tế bào, cho ra bảng kiểm kê trong @fig:c1-04-census. Hãy đọc từ trên xuống: nước, với hàng chục nghìn triệu, rồi các ion với hàng trăm triệu, rồi các protein với hàng triệu, rồi các ribosome.

::: figure fig:c1-04-census {fig=c1-04-census width=0.85 alt="Một biểu đồ với thang số đếm leo theo thừa số mười, từ một lên tới một trăm nghìn triệu. Các thanh cho một tế bào E. coli: nước gần hai mươi nghìn triệu, potassium khoảng một trăm triệu, glutamate vài chục triệu, protein khoảng ba triệu, ribosome khoảng mười tám nghìn, RNA thông tin vài nghìn, và DNA một vòng duy nhất ghi là một. Mỗi thanh được tô màu theo loại của nó: phân tử nhỏ, ion, protein, nucleic acid."}
Một bảng kiểm kê của một tế bào *E. coli*. Thang leo theo thừa số mười, nên mỗi bậc lên là nhiều gấp mười. Nước và các ion đông hơn các protein theo tỉ lệ hàng nghìn so với một, vậy mà các protein, vì khổng lồ, lại giữ phần lớn khối lượng khô. Các số đếm lấy từ tập dữ liệu `ecoli-contents`.
:::

Các ribosome đáng được nói một câu. Một tế bào phải có đủ ribosome để xây dựng mọi protein của nó. Một tế bào lớn chậm giữ khoảng tám nghìn, còn một tế bào lớn nhanh thì tới khoảng bảy mươi nghìn [@bremer1996]. Dù thế nào, ribosome vẫn là một trong những cỗ máy lớn phổ biến nhất trong tế bào, và đó là vì sao RNA chiếm một phần năm khối lượng khô.

Bây giờ hãy đặt hai loại con số cạnh nhau. Theo số đếm, tế bào phần lớn là nước và các ion: các thứ nhỏ thắng theo tỉ lệ hàng nghìn so với một. Theo khối lượng, tế bào phần lớn là protein và các đại phân tử khác: các thứ lớn thắng, bởi vì mỗi thứ nặng gấp hàng nghìn lần. Cả hai câu đều đúng, và không câu nào là toàn bộ bức tranh. Bức tranh hiện ra khi bạn hỏi không phải có bao nhiêu hay nặng bao nhiêu, mà các phân tử lớn chiếm bao nhiêu chỗ. Đó là @sec:the-crowded-cell.

::: check chk:c1-04-count-glucose
Glucose bên trong một tế bào ở khoảng \qty{0.01}{mol/L}. Dùng @der:count-from-conc và một tế bào \qty{1e-15}{L}, có khoảng bao nhiêu phân tử glucose? Số này nhiều hơn hay ít hơn số protein?
:::

::: check chk:c1-04-why-rough
@est:protein-count đã dùng khối lượng protein trung bình \qty{30000}{g/mol}. Hãy nêu hai điều về tế bào có thể làm đổi câu trả lời, và nói số đếm sẽ tăng hay giảm nếu mỗi protein lớn hơn.
:::
