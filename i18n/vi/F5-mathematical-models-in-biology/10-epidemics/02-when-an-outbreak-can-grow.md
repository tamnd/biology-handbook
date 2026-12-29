---
title: Khi nào một đợt dịch có thể lớn lên
source: content/F5-mathematical-models-in-biology/10-epidemics/02-when-an-outbreak-can-grow.md
source_hash: "5b481f20"
translator: agent:f5-ch10
reviewed_by: ""
---

Hãy chạy lại ngôi trường ấy, với một thay đổi. Hai năm trước căn bệnh đã tới đây, và 600 trong 1 000 người không thể mắc nữa. Mười người đi nghỉ về mang theo bệnh. Ngày đầu có $0.5 \times 390 \times 10/1000 = 1.95$ người mắc, và 2,5 người khỏi. Vậy hôm sau số người bệnh ít đi, và hôm sau nữa lại ít hơn. Khi mọi chuyện qua đi, có thêm 29 người đã mắc bệnh. Không có đợt dịch nào.

Mầm bệnh không thay đổi gì cả. Vậy cái gì đã thay đổi? Hãy nhìn vào một người bệnh.

## Cuốn sổ của một người

Mỗi ngày một người bệnh tạo ra $\beta S/N$ ca mới, và người ấy bệnh trung bình $1/\gamma$ ngày, ở đây là bốn ngày. Vậy trong cả thời gian bệnh, người này tạo ra

$$ \beta \frac{S}{N} \times \frac{1}{\gamma} = \frac{\beta}{\gamma} \cdot \frac{S}{N} $$

ca mới. Nếu con số ấy lớn hơn một, mỗi người bệnh để lại nhiều hơn một người bệnh khác, và số người bệnh tăng. Nếu nó nhỏ hơn một, số người bệnh giảm.

Thừa số thứ nhất là số ca mà một ca tạo ra khi gần như mọi người còn có thể mắc bệnh. Đó là [[basic-reproduction-number>|hệ số lây nhiễm cơ bản]], $R_0 = \beta/\gamma$. Nó được đọc là "R không". Nó không dính dáng gì tới ô $R$. Ở trường của ta nó là $0.5/0.25 = 2$, không có đơn vị, vì ngày đã triệt tiêu. Con số này có một lịch sử dài, bắt đầu từ việc đếm số trẻ sinh ra chứ không phải từ mầm bệnh [@heesterbeek2002].

::: derivation der:f5-10-threshold (Ngưỡng rút ra từ phương trình) {lean="none: a sign rule for one equation of a model; the statement for Lean is prop:f5-10-final-size"}
Hãy đưa $I$ ra ngoài hai số hạng của phương trình ở giữa:

$$ \frac{\mathrm{d}I}{\mathrm{d}t} = \Bigl( \beta \frac{S}{N} - \gamma \Bigr) I. $$

$I$ lớn hơn 0 chừng nào còn có người bệnh. Vậy dấu của sự thay đổi là dấu của ngoặc. Ngoặc lớn hơn 0 khi $\beta S/N > \gamma$. Hãy nhân hai vế với $N$ rồi chia cho $\beta$, cả hai đều lớn hơn 0:

$$ S > \frac{\gamma}{\beta} N = \frac{N}{R_0}. $$

*Đơn vị.* $R_0$ không có đơn vị, nên $N/R_0$ đếm người, đúng như nó phải thế. *Trường hợp riêng.* Nếu $R_0$ bằng 1 hoặc nhỏ hơn, thì $N/R_0$ ít nhất bằng $N$, và $S$ không bao giờ lớn hơn nó được: không đợt dịch nào lớn lên.
:::

::: definition def:f5-10-threshold (Ngưỡng bùng phát dịch) {lean="none: a definition; the inequality is derived in the block above"}
**Ngưỡng bùng phát dịch** của mô hình là số người cảm nhiễm $N/R_0$. Trên ngưỡng, số người bệnh tăng; dưới ngưỡng, con số ấy giảm.
:::

Với ngôi trường, ngưỡng là $1000/2 = 500$. Có 990 người cảm nhiễm thì một đợt dịch lớn lên. Có 390 người thì nó tắt dần. Hãy đọc @fig:f5-10-threshold như một cuốn sổ có phần thu và phần chi.

::: figure fig:f5-10-threshold {fig=f5-10-threshold width=1 alt="Phần a: số người bệnh theo ngày. Trong 1 000 người, với 990 người cảm nhiễm, đường liền đi lên từ 10 tới đỉnh 158 ở ngày 17,5 rồi đi xuống. Với 390 người cảm nhiễm, đường đứt nét đi xuống từ 10 ngay ngày đầu. Phần b: tốc độ tính cho mỗi người bệnh mỗi ngày theo số người cảm nhiễm từ 0 đến 1 000. Ca mới đi lên theo một đường thẳng từ 0 đến 0,5. Khỏi bệnh là một đường nằm ngang ở 0,25. Hai đường cắt nhau ở 500, là ngưỡng. Bên trái ghi giảm, bên phải ghi tăng."}
Cùng một mầm bệnh trong cùng một ngôi trường. (a) Với 990 người cảm nhiễm thì có một đợt dịch, với 390 người thì không. (b) Cuốn sổ của một người bệnh trong mỗi ngày. Số ca mới phụ thuộc vào $S$ còn việc khỏi bệnh thì không, nên hai đường cắt nhau ở một chỗ: ngưỡng.
:::

Đây là phát hiện của năm 1927. William Ogilvy Kermack là một nhà hoá học ở Edinburgh. Ngày 2 tháng 6 năm 1924, một vụ nổ trong phòng thí nghiệm hắt kiềm ăn da vào mắt Kermack và làm ông mù hẳn [@mactutorkermack]. Từ đó người khác đọc tạp chí cho ông nghe, và Kermack chuyển sang lí thuyết. Anderson Gray McKendrick, người đứng đầu phòng thí nghiệm, là một bác sĩ đã nghiên cứu nhiều năm ở Ấn Độ và từng điều hành Viện Pasteur ở Kasauli [@mactutormckendrick]. Hai người cùng hỏi xem một đợt dịch có cần một đám đông đủ dày hay không. Câu trả lời của họ gói trong một dòng: "Không trận dịch nào có thể xảy ra nếu mật độ dân số thấp hơn giá trị ngưỡng này." [@mactutorepidemics]

## Nó khởi đầu nhanh tới mức nào?

Lúc đầu $S$ gần bằng $N$, nên ngoặc gần bằng $\beta - \gamma$. Khi ấy mỗi ngày $I$ tăng thêm cùng một phần. Đó là [[exponential-growth>|tăng trưởng theo hàm mũ]], và nó có một [[doubling-time|thời gian nhân đôi]].

::: example ex:f5-10-doubling (Những ngày đầu của ngôi trường)
Tốc độ lúc đầu là $\beta - \gamma = \qty{0.5}{d^{-1}} - \qty{0.25}{d^{-1}} = \qty{0.25}{d^{-1}}$. Thời gian nhân đôi là

$$ \frac{\ln 2}{\beta - \gamma} = \frac{0.693}{\qty{0.25}{d^{-1}}} = \qty{2.8}{d}. $$

*Kiểm tra.* Từ ngày 0 đến ngày 5, bảng tăng lên 2,9 lần, còn công thức cho $e^{0.25 \times 5} = 3.5$. Bảng tăng chậm hơn, vì các bước của nó thô và $S$ đã bắt đầu vơi đi.
:::

Vậy $R_0$ không phải là một tốc độ. Hãy giảm cả $\beta$ và $\gamma$ đi một nửa: $R_0$ vẫn là 2, nhưng mỗi lần nhân đôi mất gấp đôi thời gian. $R_0$ nói *bao nhiêu*, còn tốc độ $\beta - \gamma$ nói *nhanh thế nào*.

::: check chk:f5-10-which-grows
Ở một ngôi làng 600 người, một căn bệnh có $\beta = \qty{0.3}{d^{-1}}$ và $\gamma = \qty{0.1}{d^{-1}}$. Ngưỡng là bao nhiêu? Số người bệnh có tăng không khi có 250 người cảm nhiễm? Và khi có 150 người?
:::

::: check chk:f5-10-two-ways
Hãy kể hai điều có thể thay đổi trong một ngôi trường, mầm bệnh vẫn y nguyên, mà đưa $R_0$ xuống dưới 1. Nói xem mỗi điều làm đổi tốc độ nào.
:::
