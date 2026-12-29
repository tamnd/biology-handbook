---
title: Bài tập
source: content/M1-proteins-and-enzymes/08-holding-on-to-a-partner/exercises.md
source_hash: "9f98769d"
translator: agent:m1-ch08
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:m1-08-bound-or-not {level=1 kind=context}
Trong những việc sau, việc nào là sự gắn theo nghĩa của chương này? Hãy nêu lí do cho mỗi việc.

1. Oxygen đậu trên iron của myoglobin rồi rời đi vẫn là oxygen.
2. Hai amino acid nối nhau bằng một liên kết peptide, và một phân tử nước rời ra.
3. Một protein đậu lăng giữ một phân tử glucose, và về sau chính glucose ấy bơi đi.
4. Muối lan ra trong một cốc nước.
:::

::: exercise exr:m1-08-penguin-and-whale {level=1 kind=computation}
Ở \qty{37}{°C}, myoglobin của chim cánh cụt vua và chim cánh cụt hoàng đế đầy một nửa ở khoảng \qty{2.4}{mmHg}, còn của cá voi đầu dưa ở \qty{4.85}{mmHg} [@wright2015].

1. Ở \qty{5}{mmHg}, mỗi loại đầy đến đâu?
2. Khi oxygen trong cơ giảm, loại nào thả ra dễ hơn?
:::

::: exercise exr:m1-08-find-the-constant {level=1 kind=computation}
Ở \qty{12}{µmol/L} ligand tự do, 80 phần trăm số túi của một protein đã đầy. (Số liệu đặt ra.)

1. $K_\mathrm{d}$ bằng bao nhiêu?
2. Bạn cần bao nhiêu ligand tự do để đạt 90 phần trăm?
:::

::: exercise exr:m1-08-three-clocks {level=1 kind=computation}
Ba cặp mất ligand với các hằng số tốc độ \qty{7}{s^{-1}}, \qty{0.007}{s^{-1}} và \qty{7e-6}{s^{-1}}. (Số liệu đặt ra.)

1. Thời gian bán huỷ của mỗi cặp dài bao nhiêu?
2. Năm lần thời gian bán huỷ của cặp chậm nhất dài bao nhiêu? Bạn có kiểm tra được trong một buổi chiều không?
:::

::: exercise exr:m1-08-factor-of-81 {level=2 kind=derivation}
Hãy chứng tỏ rằng với một protein có một túi, ligand tự do phải tăng 81 lần để đi từ 10 đến 90 phần trăm đầy. Rồi tìm số lần để đi từ 20 đến 80 phần trăm. Vì sao $K_\mathrm{d}$ không có mặt trong câu trả lời?
:::

::: exercise exr:m1-08-set-b {level=2 kind=data}
Bộ B của thư mục dữ liệu `fad-binding` được đo với \qty{5}{µmol/L} FAD và với một phân tử nhỏ khác trong protein bạn ghép MnmE [@maresmejia2025]. Một số giá trị trung bình của nó ở trong bảng.

| MnmG toàn phần (\unit{µmol/L}) | Ánh sáng |
| --- | --- |
| 0,17 | 82,44 |
| 2,76 | 73,87 |
| 5,52 | 65,46 |
| 11,0 | 54,69 |
| 22,6 | 43,92 |
| 76,8 | 38,12 |

1. Ánh sáng ở đúng giữa hàng đầu và hàng cuối là bao nhiêu? Nó nằm giữa hai hàng nào?
2. Tìm protein toàn phần tại điểm nửa từ một hình vẽ, rồi tìm $K_\mathrm{d}$.
3. Ở bộ B, túi giữ FAD chặt hơn ở bộ C của bài thực hành. Chặt hơn bao nhiêu lần? FAD ở đây có đủ khan hiếm để bỏ qua phần hiệu chỉnh không?
:::

::: exercise exr:m1-08-exact-or-short {level=2 kind=computation}
Một ống chứa \qty{2}{µmol/L} một protein và \qty{10}{µmol/L} ligand của nó. Hằng số phân li là \qty{3}{µmol/L}. (Số liệu đặt ra.)

1. Theo công thức ngắn, lấy ligand toàn phần thế chỗ ligand tự do, bao nhiêu phần protein đã đầy?
2. Theo phương trình đúng thì bao nhiêu phần? Hãy thử lại câu trả lời bằng định nghĩa của $K_\mathrm{d}$.
3. Ở đây công thức ngắn có đủ tốt không, nếu phép đo của bạn có sai số năm phần trăm?
:::

::: exercise exr:m1-08-your-store {level=2 kind=estimation}
Giả sử một người có \qty{28}{kg} cơ, với \qty{10}{g} myoglobin trong mỗi kilôgam, và lúc nghỉ dùng \qty{0.25}{L} oxygen trong một phút. (Khối lượng cơ và lượng oxygen dùng là những số tròn cho bài này.)

1. Myoglobin của người này giữ được bao nhiêu lít oxygen? Hãy dùng kết quả của @ex:m1-08-whale-store.
2. Lúc nghỉ, lượng ấy đủ cho bao lâu?
3. Khi làm việc nặng, cũng các cơ ấy dùng khoảng gấp mười lần. Khi đó đủ cho bao lâu? Myoglobin có ích gì, nếu không phải là một cái kho cho lần lặn dài?
:::

::: exercise exr:m1-08-lost-contact {level=2 kind=computation}
Một protein giữ một đường với $K_\mathrm{d} = \qty{20}{µmol/L}$ ở \qty{25}{°C}. Một amino acid bị đổi, và giá trị mới là \qty{2}{mmol/L}. (Số liệu đặt ra.)

1. Cái giữ yếu đi bao nhiêu kilôjun trong một mol?
2. Đường trong protein đã đổi rời đi nhanh hơn. Tốc độ đến vẫn như cũ. $k_\mathrm{off}$ thay đổi bao nhiêu lần?
3. Một người bạn kết luận rằng mạch bên đã mất từng tạo một liên kết hydrogen với đường. Kết luận này có chắc không?
:::

::: exercise exr:m1-08-design-a-control {level=2 kind=context}
Bạn nghĩ rằng valine 68 của myoglobin giúp giữ oxygen vì nó lấp đầy khoảng trống bên cạnh oxygen. Hãy lập kế hoạch một thí nghiệm. Nói bạn đổi cái gì, đo cái gì, cần hai đối chứng nào, và kết quả nào sẽ chống lại ý của bạn.
:::

::: exercise exr:m1-08-charge-of-the-ancestors {level=2 kind=data}
Mirceta và các cộng sự vẽ một đường thẳng qua các loài thú đang sống. Lấy lượng myoglobin tối đa, tính bằng miligam cho mỗi gam cơ. Logarit cơ số mười của nó bằng $0.220$ nhân với điện tích toàn phần cộng $0.511$. Với hai tổ tiên của cá voi, họ tính điện tích từ các trình tự dựng lại [@mirceta2013]. Nó là +1,1 ở con vật sống cách đây khoảng 54 triệu năm, và +3,7 ở con vật sống cách đây khoảng 36 triệu năm.

1. Đường thẳng ấy cho mỗi tổ tiên bao nhiêu myoglobin?
2. Trong bài này, những con số nào được đo, và những con số nào đến từ một mô hình?
3. Điều này gợi ý gì về việc lặn của hai con vật, và nó không chứng tỏ điều gì?
:::

::: exercise exr:m1-08-two-for-one {level=3 kind=derivation}
Hai ligand, L và M, khớp vào cùng một túi, nhưng không bao giờ cùng lúc. Các hằng số phân li là $K_\mathrm{L}$ và $K_\mathrm{M}$.

1. Viết tỉ phần các túi đang giữ L theo $[\mathrm{L}]$, $[\mathrm{M}]$ và hai hằng số.
2. Chứng tỏ rằng đường cong theo $[\mathrm{L}]$ giữ nguyên hình dạng, còn điểm nửa của nó dời đi.
3. Bạn biết $K_\mathrm{L}$ và chỉ nhìn thấy được L. Làm sao dùng điều này để đo $K_\mathrm{M}$ của một ligand mà bạn không nhìn thấy?
:::

::: exercise exr:m1-08-plan-the-rack {level=3 kind=estimation}
Bạn chờ đợi một hằng số phân li gần \qty{10}{pmol/L} và một tốc độ đến gần \qty{1e7}{L/(mol.s)}. (Số liệu đặt ra.) Hãy lập kế hoạch phép đo trên một trang giấy: chờ bao lâu, dùng bao nhiêu ligand đã đánh dấu, những nồng độ protein nào, và hai đối chứng nào. Với mỗi điều, hãy nêu một lí do kèm một con số.
:::

::: exercise exr:m1-08-watch-it-fill {level=3 kind=computation}
Hãy lấy một tờ giấy kẻ nhiều hàng hoặc một bảng tính. Một túi có $k_\mathrm{on}[\mathrm{L}] = \qty{0.02}{s^{-1}}$ và $k_\mathrm{off} = \qty{0.01}{s^{-1}}$. Lúc đầu mọi túi đều rỗng, và ligand tự do không đổi.

1. Theo từng bước năm giây, đến 300 giây, tính xem trong 1 000 túi có bao nhiêu túi đầy lên và bao nhiêu túi vơi đi. Vẽ tỉ phần túi đầy.
2. Nó ngừng thay đổi ở tỉ phần nào? So với công thức.
3. Sau bao lâu thì đạt một nửa giá trị cuối? Hằng số tốc độ nào trong hai hằng số, hay kết hợp nào của chúng, cho thời gian ấy?
4. Làm lại với một phần mười lượng ligand. Cân bằng đến sớm hơn hay muộn hơn?
:::

::: exercise exr:m1-08-a-set-that-does-not-end {level=3 kind=data}
Mở thư mục dữ liệu `fad-binding` và vẽ bộ A, nơi MnmG đứng không có bạn ghép. Bài báo cho nó hằng số phân li 74 ± 18, tính bằng micromol trong một lít [@maes2025].

1. Ánh sáng có đi đến một đoạn cuối nằm ngang không? Điều đó ảnh hưởng gì đến điểm nửa?
2. Tìm điểm nửa hai lần: một lần lấy ánh sáng thấp nhất đo được làm đầu cuối, và một lần lấy đầu cuối thấp hơn ba đơn vị. Hai giá trị $K_\mathrm{d}$ cách nhau bao xa?
3. Viết ba câu cho một người phản biện: bộ này cho thấy chắc chắn điều gì, không cho thấy điều gì, và bạn sẽ thêm những ống nào.
:::
