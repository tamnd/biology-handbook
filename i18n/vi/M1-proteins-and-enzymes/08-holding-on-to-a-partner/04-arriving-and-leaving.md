---
title: Đến và rời đi
source: content/M1-proteins-and-enzymes/08-holding-on-to-a-partner/04-arriving-and-leaving.md
source_hash: "92baae7b"
translator: agent:m1-ch08
reviewed_by: ""
---

Hãy đập một quả trứng và nhìn lòng trắng. Nó chứa một protein tên là avidin, và avidin giữ biotin, một vitamin. Hãy làm đầy bốn túi của nó, rửa trôi phần thừa, rồi một tháng sau quay lại. Phần lớn biotin vẫn nằm trong túi. Theo tốc độ mà Michael Green đo được, sau khoảng 90 ngày vẫn còn một nửa ở đó [@delgadillo2019].

Một oxygen ở lại trong myoglobin khoảng một phần hai mươi giây. Hằng số phân li đã cho bạn biết một protein đầy *đến mức nào* ở trạng thái nghỉ. Mục này thêm vào một cái đồng hồ.

## Hai tốc độ gặp nhau

Một ligand chỉ có thể đến khi nó đụng phải một túi rỗng. Số ligand tự do gấp đôi thì việc ấy xảy ra gấp đôi, và số túi rỗng gấp đôi cũng thế. Vậy tốc độ đến là một [[rate-constant|hằng số tốc độ]] nhân với cả hai nồng độ: $k_\mathrm{on}[\mathrm{P}][\mathrm{L}]$.

Rời đi là chuyện khác. Nó không phụ thuộc vào các ligand bên ngoài. Trong mỗi giây, mỗi phức hợp rời ra với cùng một xác suất. Vậy tốc độ rời đi là $k_\mathrm{off}[\mathrm{PL}]$. @fig:m1-08-on-off cho thấy hai tốc độ gặp nhau như thế nào.

::: mechanism mech:m1-08-on-off (Từ lúc trộn đến cân bằng, rồi đến lúc thả ra)
1. Bạn trộn protein với ligand. Mọi túi đều rỗng, nên ligand đến nhanh, và hầu như chưa có ligand nào rời đi.
2. Các túi đầy lên. Túi rỗng ít đi, nên mỗi giây ít ligand đến hơn. Túi đầy nhiều lên, nên nhiều ligand rời đi hơn.
3. Hai tốc độ bằng nhau. Ligand vẫn đến và đi, nhưng số túi đầy không đổi. Đó là cân bằng.
4. Bạn rửa trôi ligand tự do. Bây giờ không còn ligand nào đến. Những ligand trong túi lần lượt rời đi, và cứ sau mỗi thời gian bán huỷ thì mất một nửa.

::: figure fig:m1-08-on-off {fig=m1-08-on-off width=1 alt="Bốn hình, mỗi hình có sáu protein mang một khía, các ligand là những chấm, và mũi tên cho hai tốc độ. Hình a: mọi khía đều rỗng, và mũi tên đến thì dài. Hình b: hai khía đầy, và cả hai mũi tên dài vừa. Hình c: bốn khía đầy, và hai mũi tên bằng nhau. Hình d: không còn chấm tự do, hai khía đầy, và chỉ có mũi tên rời đi."}
Bốn thời điểm của cùng sáu protein. Các mũi tên thay cho tốc độ. (a) Vừa trộn xong. (b) Đang đầy lên. (c) Cân bằng. (d) Sau khi ligand tự do bị rửa trôi. Đây là hình vẽ và không đúng tỉ lệ.
:::
:::

Ở cân bằng, $k_\mathrm{on}[\mathrm{P}][\mathrm{L}]$ bằng $k_\mathrm{off}[\mathrm{PL}]$. Chuyển các nồng độ về một vế, và bạn có định nghĩa ở mục trước:

$$ K_\mathrm{d} = \frac{[\mathrm{P}][\mathrm{L}]}{[\mathrm{PL}]} = \frac{k_\mathrm{off}}{k_\mathrm{on}}. $$

Vậy con số bạn đọc từ một đường cong ở trạng thái nghỉ cũng là tỉ số của hai tốc độ. [[half-life|Thời gian bán huỷ]] của phức hợp thì chỉ đến từ tốc độ thứ hai, như với mọi bước bậc một: $t_{1/2} = 0.693/k_\mathrm{off}$.

::: example ex:m1-08-how-long-oxygen-stays (Một oxygen ở lại bao lâu?)
Với myoglobin cá nhà táng ở \qty{20}{°C} và pH 7,0, oxygen đến với $k_\mathrm{on}$ khoảng $16$ cho mỗi giây và mỗi micromol trong một lít [@boechi2013]. Hằng số phân li khoảng \qty{0.9}{µmol/L} [@birukou2010].

*Rời đi.* $k_\mathrm{off}$ bằng $k_\mathrm{on}$ nhân $K_\mathrm{d}$: $16 \times 0.9 = 14.4$ cho mỗi giây.

*Thời gian bán huỷ.* $0.693/14.4 = 0.048$ giây. Sau một phần hai mươi giây, một nửa số oxygen đã rời đi.
:::

## Hai cách có khớp nhau không?

Bạn có thể đọc $K_\mathrm{d}$ từ một đường cong gắn, hoặc đo hai tốc độ, mỗi tốc độ trong một thí nghiệm riêng, rồi chia. Nếu bức tranh về đến và rời đi là đúng, hai con đường phải cho cùng một con số.

::: evidence ev:m1-08-two-roads (Một hằng số theo hai con đường)
*Câu hỏi.* Hằng số phân li lấy từ một đường cong ở cân bằng có bằng tỉ số của hai tốc độ đo được không?

*Phương pháp.* Inga Jarmoskaite và các cộng sự dùng Puf4, một protein của nấm men bánh mì giữ một mẩu RNA ngắn. Để có đường cong, họ trộn một lượng vết RNA đã đánh dấu với ngày càng nhiều protein, chờ, rồi đo lượng RNA đã gắn. Để có các tốc độ, họ theo dõi sự gắn theo thời gian. Để thấy sự rời đi, họ đổ vào rất nhiều RNA không đánh dấu, nên mẩu đánh dấu nào rời ra thì không bị bắt lại nữa [@jarmoskaite2020].

*Đối chứng.* Họ lặp lại đường cong sau những thời gian chờ khác nhau, cho đến khi chờ lâu hơn cũng không đổi gì.

*Kết quả.* Ở \qty{25}{°C}, đường cong cho 120 ± 30 picomol trong một lít và các tốc độ cho 130 ± 30. Ở \qty{0}{°C}, đường cong cho 1,39 ± 0,09 và các tốc độ cho 1,02 ± 0,08.

*Loại trừ.* Khả năng đường cong cho thấy một thứ khác chứ không phải sự cân bằng giữa đến và rời đi. Hai con đường khớp nhau trong phạm vi sai số ở nhiệt độ cao hơn, và lệch nhau chừng một phần ba ở nhiệt độ thấp hơn.

*Còn bỏ ngỏ.* Khoảng chênh ở \qty{0}{°C} lớn hơn các sai số đã nêu. Những sai số như vậy không tính đến một lỗi nằm trong mọi lần lặp, chẳng hạn một nồng độ sai.
:::

Đối chứng của thí nghiệm này dạy một quy tắc hay bị bỏ quên. Ở nồng độ thấp, một cặp giữ chặt cần thời gian dài mới tới cân bằng. Trường hợp chậm nhất là khi có ít ligand. Khi ấy thời gian do một mình $k_\mathrm{off}$ quyết định, và khoảng năm lần thời gian bán huỷ đưa bạn đi được 97 phần trăm quãng đường.

::: example ex:m1-08-how-long-to-wait (Bạn phải chờ bao lâu?)
*Ở* \qty{25}{°C}, Puf4 mất RNA với tốc độ \qty{0.014}{s^{-1}} [@jarmoskaite2020]. Thời gian bán huỷ là $0.693/0.014 = 49.5$ giây. Năm lần như thế là $5 \times 49.5 = 247.5$ giây, khoảng bốn phút.

*Ở* \qty{0}{°C}, tốc độ là \qty{2.92e-5}{s^{-1}}. Thời gian bán huỷ là $0.693/0.0000292 = 23733$ giây, tức 6,6 giờ. Năm lần như thế là 33 giờ.

*Hệ quả.* Trên đá lạnh, sau nửa giờ, protein trông yếu hơn thực tế nhiều. Khi các tác giả thử như vậy, kết quả sai bảy lần.
:::

## Chặt phần lớn nghĩa là rời đi chậm

Hai protein giữ cùng một ligand, và một protein giữ chặt hơn một nghìn lần. Tỉ số $k_\mathrm{off}/k_\mathrm{on}$ nhỏ hơn một nghìn lần. Tốc độ nào trong hai tốc độ đã thay đổi?

Tốc độ đến có một cái trần. Trước hết các phân tử phải gặp nhau, và chúng gặp nhau nhờ [[diffusion>|khuếch tán]], bị xô đẩy qua nước. Không túi nào bắt được một ligand chưa đến. Tốc độ rời đi không có giới hạn như thế. Nó có thể giảm, giảm mãi, khi ngày càng nhiều tiếp xúc phải mở ra cùng một lúc.

Các kháng thể cho thấy rõ điều này. Một *kháng thể* là một protein của máu giữ một loại phân tử lạ, và Tập S22 kể cơ thể làm gì với nó. Patrick England và các cộng sự đổi từng amino acid trong một kháng thể giữ lysozyme, enzyme của lòng trắng trứng. Tốc độ đến gần như không đổi ở tất cả chúng. Tốc độ rời đi thì chênh nhau hơn một nghìn lần [@england1997].

Eric Boder và các cộng sự đi xa hơn theo chiều kia. Họ đổi một mảnh kháng thể một cách ngẫu nhiên, chọn ra những mảnh giữ chặt nhất, rồi lặp lại. Hằng số đối với ligand của nó, một chất màu xanh lục, giảm từ khoảng \qty{0.3}{nmol/L} xuống \qty{0.27}{pmol/L}, thấp hơn một nghìn lần. Mảnh tốt nhất thả ra với thời gian bán huỷ năm ngày [@boder2000]. Vậy tiên đoán thứ hai của bạn đã có câu trả lời: trong các trường hợp này, protein giữ chặt hơn thì thả ra chậm hơn.

Đây không phải là một định luật của tự nhiên. Việc đến cũng có thể chậm, chẳng hạn khi cái túi phải mở ra trước. Nếu bạn cần biết một ligand ở lại bao lâu, hãy đo thời gian.

::: check chk:m1-08-same-constant
Hai cặp có cùng hằng số phân li. Ở cặp A, cả hai tốc độ đều nhanh gấp một trăm lần ở cặp B. Điều gì giống và điều gì khác khi bạn trộn chúng, và khi bạn rửa trôi ligand?
:::

::: check chk:m1-08-rate-from-ratio
Một phức hợp có $K_\mathrm{d}$ bằng \qty{10}{nmol/L}, và $k_\mathrm{on}$ là \qty{1e6}{L/(mol.s)}. Thời gian bán huỷ của nó dài bao nhiêu? Bạn sẽ chờ bao lâu trước khi đo một đường cong gắn?
:::
