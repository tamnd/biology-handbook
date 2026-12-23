---
title: Đếm bằng mol
source: content/F2-chemistry-for-biology/08-balance/03-counting-with-moles.md
source_hash: 0c882440
translator: agent:f2-ch08
reviewed_by: ""
---

Một phương trình cân bằng cho bạn biết nhiều hơn là các nguyên tử khớp nhau. Các hệ số cho tỉ lệ mà các chất phản ứng, đếm theo đơn vị trọn vẹn. Trong sự cháy của glucose, $\mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2} \rightarrow 6\,\mathrm{CO_2} + 6\,\mathrm{H_2O}$, một đơn vị glucose gặp sáu đơn vị oxygen và tạo ra sáu đơn vị carbon dioxide. Cùng tỉ lệ đó giữ với bất kỳ số đơn vị nào, miễn là bạn phóng chúng cùng nhau. Một glucose với sáu oxygen cũng như một tá glucose với sáu tá oxygen, hay một [[mole>]] glucose với sáu mol oxygen.

Bước cuối đó là bước hữu dụng. Bạn không thể đếm từng phân tử trên một cái cân, nhưng bạn có thể cân một mol. Mol, từ Chương 7, là một số đếm cố định các thứ, và khối lượng mol là khối lượng của một mol tính bằng gam. Vậy các hệ số của một phương trình cân bằng là một công thức nấu ăn tính bằng mol, và khối lượng mol đổi mol thành gam mà bạn đo được. Việc tính lượng của một chất từ lượng của một chất khác, qua phương trình cân bằng, được gọi là tỉ lượng.

::: definition def:f2-08-stoichiometry (Tỉ lượng) {lean="none: a term of chemistry, not a statement of mathematics"}
**Tỉ lượng** là việc dùng các hệ số của một phương trình cân bằng để tính lượng của một chất trong một phản ứng từ lượng của một chất khác. Các hệ số cho tỉ lệ của các lượng tính theo mol. Để đi từ một khối lượng sang một khối lượng, bạn đổi khối lượng thành mol bằng khối lượng mol. Rồi bạn dùng tỉ lệ để tìm số mol của chất kia, và đổi các mol đó về một khối lượng.
:::

@fig:f2-08-mole-road vẽ điều này như một con đường với ba điểm dừng. Bạn không thể nhảy thẳng từ gam sang gam, vì tỉ lệ trong phương trình là một tỉ lệ của mol, không phải của gam. Bạn phải đi xuống mol, băng qua trên tỉ lệ, rồi đi lên lại gam.

::: figure fig:f2-08-mole-road {fig=f2-08-mole-road width=0.9 alt="Một bản đồ đường với bốn hộp xếp hình chữ U. Trên bên trái, khối lượng của chất A tính bằng gam. Một mũi tên đi xuống ghi chia cho khối lượng mol của A dẫn tới mol của A. Một mũi tên sang phải ghi nhân với tỉ lệ từ phương trình dẫn tới mol của B. Một mũi tên đi lên ghi nhân với khối lượng mol của B dẫn tới hộp trên bên phải, khối lượng của chất B tính bằng gam. Một mũi tên đứt nét đi thẳng ngang qua đỉnh từ khối lượng A sang khối lượng B bị gạch chéo, để cho thấy bạn không thể đi theo lối đó."}
Con đường từ một khối lượng sang một khối lượng. Đi xuống từ gam sang mol bằng khối lượng mol, băng qua trên tỉ lệ mol từ phương trình cân bằng, rồi đi lên lại gam. Lối đi thẳng ngang qua bị gạch chéo: gam không phản ứng theo tỉ lệ của phương trình, mol mới phản ứng.
:::

Bây giờ hãy đưa con đường vào việc với câu hỏi mở đầu. Một cái cây phải lấy vào bao nhiêu carbon dioxide để dựng một kilôgam đường? Đọc phương trình quang hợp, chính là sự cháy của glucose chạy ngược lại: $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \rightarrow \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2}$. Một mol glucose đến từ sáu mol carbon dioxide.

::: example ex:f2-08-co2-for-sugar (Carbon dioxide để làm một kilôgam đường)
Một cái cây dựng $m_\mathrm{g} = \qty{1.00}{kg}$ glucose. Khối lượng mol của glucose là $M_\mathrm{g} = \qty{180}{g/mol}$ và của carbon dioxide $M_\mathrm{c} = \qty{44}{g/mol}$ [@flowers2019]. Trước hết đổi khối lượng của glucose thành mol:
$$ n_\mathrm{g} = \frac{m_\mathrm{g}}{M_\mathrm{g}} = \qty{5.56}{mol}. $$
Phương trình cho sáu mol carbon dioxide cho mỗi mol glucose, nên
$$ n_\mathrm{c} = 6\,n_\mathrm{g} = \qty{33.3}{mol}. $$
Đổi cái đó về một khối lượng:
$$ m_\mathrm{c} = n_\mathrm{c}\,M_\mathrm{c} = \qty{1.47}{kg}. $$
Để dựng một kilôgam đường, một cái cây phải lấy vào khoảng 1,5 kg carbon dioxide từ không khí. Carbon của chất khí đó trở thành carbon của đường.
:::

Kết quả của @ex:f2-08-co2-for-sugar là trái tim của câu đố van Helmont. Một cái cây kéo vào nhiều hơn trọng lượng của chính nó dưới dạng khí để dựng các loại đường của nó, và các loại đường trở thành gỗ. Khối lượng đến từ không khí, qua một chất khí bạn không thấy được, theo một tỉ lệ bạn đọc thẳng ra từ phương trình cân bằng. @sec:carbon-into-wood phóng điều này lên cả cái cây.

::: check chk:f2-08-ratio-reads
Trong phương trình $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \rightarrow \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2}$, bao nhiêu mol khí oxygen được nhả ra cho mỗi mol glucose được dựng? Bao nhiêu mol nước được dùng?
:::

::: check chk:f2-08-why-moles
Một người đọc dùng phương trình như một công thức nấu ăn tính bằng gam: "6 gam carbon dioxide cho mỗi gam glucose". Vì sao điều này sai? Bạn phải làm gì với gam trước?
:::
