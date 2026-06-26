
import ejmplo 


def test_R01_validacion_fecha_pasada(monkeypatch, capsys):
    inputs = iter(["Leche", "1200", "10", "0", "2024-01-01"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    
    ejmplo.registrar_producto()
    captured = capsys.readouterr()
    
    assert "error" in captured.out.lower() or "inválida" in captured.out.lower()


def test_R02_calculo_descuento_porcentual(monkeypatch, capsys):
    inputs = iter(["1000", "5", "10"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    
    ejmplo.calcular_valor_stock()
    captured = capsys.readouterr()
    
    assert "4500.0" in captured.out


def test_R04_seguridad_control_roles(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda _: "Yogurt de Frutilla")
    
    ejmplo.eliminar_registro("Bodeguero")
    captured = capsys.readouterr()
    
    assert "denegado" in captured.out.lower()